# Resimleri ve kadran dosyasini (res/raw/watchface.xml) uretir. Calistir: python uret.py, sonra derle.ps1
import math, os
from PIL import Image, ImageChops, ImageDraw
os.chdir(os.path.dirname(os.path.abspath(__file__)))
D = 'res/drawable-nodpi/'; K = 4
KIRMIZI = '[CONFIGURATION.renk]'  # kisisellestirme: rengi kullanan resimler beyaz cizilir, kadranda boyanir
BOYA = f'tintColor="{KIRMIZI}"'

# --- kisisellestirme (kadrana basili tut > kalem)
RENKLER = [('Red', 'Kırmızı', '#FF3B30'), ('Orange', 'Turuncu', '#FF9500'), ('Yellow', 'Sarı', '#FFD60A'), ('Green', 'Yeşil', '#30D158'), ('Turquoise', 'Turkuaz', '#40E0D0'),
    ('Blue', 'Mavi', '#409CFF'), ('Purple', 'Mor', '#BF7BFF'), ('Pink', 'Pembe', '#FF6FAE'), ('White', 'Beyaz', '#FFFFFF')]
# yalnizca saglikcilar; ilk yazi yeni yukleyenlerde gorunur
YAZILAR = ['PARAMEDIC', 'NURSE', 'DOCTOR', 'EMT', 'EMS', 'MEDIC', 'SURGEON', 'MIDWIFE', 'DENTIST', 'PHARMACIST', 'THERAPIST', 'CAREGIVER', 'ICU', 'ER',
    'PARAMEDİK', 'HEMŞİRE', 'DOKTOR', 'HEKİM', 'ATT', 'EBE', 'CERRAH', 'DİŞ HEKİMİ', 'ECZACI', 'ACİL', 'AMBULANS']
assert all(len(y) <= 10 for y in YAZILAR)
metin = {'ad': ('MedPulse', 'MedPulse'), 'renk': ('Color', 'Renk'), 'yazi': ('Title', 'Yazı')}
def ad(k, en, tr=None): metin[k] = (en, tr or en); return k
def liste(id, baslik, ilk, secenekler):
    return f'<ListConfiguration id="{id}" displayName="{baslik}" defaultValue="{ilk}">' + ''.join(f'<ListOption id="{i}" displayName="{g}" />' for i, g in secenekler) + '</ListConfiguration>'
AYARLAR = ('<UserConfigurations><ColorConfiguration id="renk" displayName="renk" defaultValue="0">'
    + ''.join(f'<ColorOption id="{i}" displayName="{ad(f"renk{i}", a, b)}" colors="{r}" />' for i, (a, b, r) in enumerate(RENKLER)) + '</ColorConfiguration>'
    + liste('yazi', 'yazi', YAZILAR[0], [(y, ad(f'yazi{i}', y)) for i, y in enumerate(YAZILAR)])
    + '</UserConfigurations>')

def kaydet(im, ad): im.resize((im.width // K, im.height // K), Image.LANCZOS).save(D + ad + '.png')

# nabiz cizgisi: iki atim
W, H = 400, 70
# akan serit: bir atim 110 nokta; ciz() ile UC_Y ayni noktalari kullanir, uc hep cizginin uzerinde kalir
ATIM = 110; UC_X = 400
sekil = [(0,0),(12,0),(16,-3),(20,-7),(24,-8),(28,-6),(32,-2),(35,0),(41,0),(44,5),(49,-32),(54,14),(58,0),(68,-1),(74,-5),(80,-10),(85,-11),(90,-8),(95,-3),(100,0),(110,0)]
im = Image.new('RGBA', (5 * ATIM * K, H * K), (255, 255, 255, 0))
ImageDraw.Draw(im).line([((x + k * ATIM) * K, (36 + y) * K) for k in range(5) for x, y in sekil], fill='white', width=3 * K, joint='curve'); kaydet(im, 'nabiz')
im = Image.new('RGBA', (480, H))
for x in range(480):
    im.paste((0, 0, 0, 255 if x < 40 or x > UC_X else max(0, 255 - (x - 40) * 255 // 110)), (x, 0, x + 1, H))
im.save(D + 'maske.png')
# dakikada 60 atim, saniyeyle senkron: tepe (sekil'de x=49) uca tam saniye basinda gelir
# saniyede KARE cizim; ilk adim hep tam tepeye denk gelir, yoksa uc bazi atimlari atliyor
KARE = 9
U = f'((floor([MILLISECOND] * {KARE} / 1000) / {KARE} + {49 / ATIM:.4f}) % 1) * {ATIM}'
def uc_y(s):  # sekil uzerinde dogrusal ara deger, ikili arama
    if len(s) == 2:
        (x0, y0), (x1, y1) = s; return f'({y0} + ({U} - {x0}) * {(y1 - y0) / (x1 - x0):.4f})'
    m = len(s) // 2; return f'({U} &lt; {s[m][0]} ? {uc_y(s[:m + 1])} : {uc_y(s[m:])})'


# simgeler 28x28
def simge(ad, ciz):
    im = Image.new('RGBA', (28 * K, 28 * K), (255, 255, 255, 0)); ciz(ImageDraw.Draw(im)); kaydet(im, ad)
s = lambda *a: [v * K for v in a]
def kalp(d):
    pts = [(14 + .78 * 16 * math.sin(t) ** 3, 13 - .78 * (13 * math.cos(t) - 5 * math.cos(2*t) - 2 * math.cos(3*t) - math.cos(4*t))) for t in [i * math.pi / 60 for i in range(120)]]
    d.polygon([(x * K, y * K) for x, y in pts], fill='white')
def pil_bos(d):  # kisik ekranda ici bos: dolu yer kaysa da ust uste biner, surekli yanar
    d.rounded_rectangle(s(8, 5, 20, 25), 3 * K, outline='white', width=2 * K); d.rectangle(s(11, 2, 17, 5), fill='white')
def pil(d): pil_bos(d); d.rectangle(s(11, 12, 17, 22), fill='white')
def adim(d):  # iki ayak izi
    for x, y in ((4, 9), (16, 2)):
        d.ellipse(s(x, y, x + 8, y + 11), fill='white'); d.ellipse(s(x + 1, y + 12, x + 7, y + 17), fill='white')
simge('kalp', kalp); simge('pil', pil); simge('pil_bos', pil_bos); simge('adim', adim)

# dis cizgiler
im = Image.new('RGBA', (480 * K, 480 * K), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
for i in range(60):
    a = math.radians(i * 6); b = i % 5 == 0; r = 220 if b else 227
    d.line([(240 + q * math.sin(a)) * K if e == 0 else (240 - q * math.cos(a)) * K for q in (r, 236) for e in (0, 1)], fill='#FFFFFF' if b else '#5A5A60', width=(4 if b else 2) * K)
kaydet(im, 'cizgiler')

GIZLE = '<Variant mode="AMBIENT" target="alpha" value="0" />'
def resim(ad, x, y, w, h, ek=GIZLE, boya=''): return f'<PartImage x="{x}" y="{y}" width="{w}" height="{h}" {boya}>{ek}<Image resource="{ad}" /></PartImage>'
def yazi(x, y, w, h, boy, renk, sablon, ifade=(), agirlik='NORMAL', hiza='CENTER', ek=GIZLE, aralik=0):
    ic = f'<Template>{sablon}' + ''.join(f'<Parameter expression="{i}" />' for i in ifade) + '</Template>' if ifade else sablon
    return (f'<PartText x="{x}" y="{y}" width="{w}" height="{h}">{ek}<Text align="{hiza}"><Font family="SYNC_TO_DEVICE" size="{boy}" weight="{agirlik}" color="{renk}" letterSpacing="{aralik}">{ic}</Font></Text></PartText>')
def saat(bicim, x, hiza, renk, agirlik='MEDIUM', ek=GIZLE):
    return (f'<DigitalClock x="{x}" y="102" width="210" height="180">{ek}'
            f'<TimeText format="{bicim}" hourFormat="24" align="{hiza}" x="0" y="0" width="210" height="180"><Font family="SYNC_TO_DEVICE" size="150" weight="{agirlik}" color="{renk}" /></TimeText></DigitalClock>')
def ortak(ek, pil='pil'):  # iki ekranda da gorunenler
    return [yazi(80, 78, 320, 38, 27, '#FFFFFF', '%s %s %s', ('[DAY]', '[MONTH_F]', '[DAY_OF_WEEK_F]'), ek=ek),
            resim(pil, 226, 342, 28, 28, ek=ek), yazi(180, 370, 120, 36, 29, '#FFFFFF', '%%%s', ('[BATTERY_PERCENT]',), 'BOLD', ek=ek)]
# yanma korumasi: kisik ekrandaki her sey dakikada bir hem yatay hem dikey 4 nokta kayar (-12..12).
# Donguler 12 ve 10 dakika: ayni yere bir saatte en cok birkac kez gelir
KAY_X = 'abs([MINUTE] % 12 - 6) * 4 - 12'
KAY_Y = 'abs([MINUTE] % 10 - 5) * 4.8 - 12'

parcalar = [
    # akan parcalar tek grupta gizlenir ki kisik ekranda bosuna hesaplanmasin
    f'<Group name="ekg" x="0" y="0" width="480" height="480">{GIZLE}',
    f'<PartImage x="{UC_X - 4 * ATIM}" y="268" width="{5 * ATIM}" height="{H}" {BOYA}><Transform target="x" value="{UC_X - 4 * ATIM} - {U}" /><Image resource="nabiz" /></PartImage>',
    resim('maske', 0, 268, 480, H, ek=''),
    f'<PartDraw x="{UC_X - 6}" y="298" width="12" height="12"><Transform target="y" value="298 + {uc_y(sekil)}" /><Ellipse x="0" y="0" width="12" height="12"><Fill color="#FFFFFF" /></Ellipse></PartDraw>',
    '</Group>',
    resim('cizgiler', 0, 0, 480, 480),
    # saniye noktasi
    f'<Group name="saniye" x="0" y="0" width="480" height="480" pivotX="0.5" pivotY="0.5">{GIZLE}<Transform target="angle" value="[SECOND] * 6" />'
    f'<PartDraw x="0" y="0" width="480" height="480"><Ellipse x="232" y="4" width="16" height="16"><Fill color="{KIRMIZI}" /></Ellipse></PartDraw></Group>',
    yazi(110, 42, 260, 30, 22, KIRMIZI, '%s', ['[CONFIGURATION.yazi]'], 'BOLD', aralik=0.25),
    *ortak(GIZLE),
    saat('hh', 20, 'END', '#FFFFFF'), saat('mm', 250, 'START', '#FFFFFF'),
    yazi(225, 118, 30, 140, 110, KIRMIZI, ':', agirlik='BOLD'),
    # kisik ekran: ince saat ve duran beyaz cizgi
    f'<Group name="kisik" x="0" y="0" width="480" height="480" alpha="0"><Variant mode="AMBIENT" target="alpha" value="255" />'
    f'<Transform target="x" value="{KAY_X}" /><Transform target="y" value="{KAY_Y}" />',
    *ortak('', 'pil_bos'), saat('hh', 20, 'END', '#909090', 'THIN', ''), saat('mm', 250, 'START', '#909090', 'THIN', ''),
    resim('nabiz_kisik', 0, 268, 480, 70, ek=''),
    '</Group>',
    resim('kalp', 104, 342, 28, 28, boya=BOYA), yazi(68, 370, 100, 36, 29, '#FFFFFF', '%s', ("[HEART_RATE] &gt; 0 ? round([HEART_RATE]) : &quot;--&quot;",), 'BOLD'),
    resim('adim', 348, 342, 28, 28), yazi(312, 370, 100, 36, 29, '#FFFFFF', '%s', ('[STEP_COUNT]',), 'BOLD'),
    yazi(190, 408, 100, 36, 26, '#D8D8DC', '%s°', ('[WEATHER.IS_AVAILABLE] ? [WEATHER.TEMPERATURE] : &quot;--&quot;',)),
]
open('res/raw/watchface.xml', 'w', encoding='utf-8').write('<?xml version="1.0" encoding="utf-8"?>\n<WatchFace width="480" height="480" clipShape="NONE">\n<Metadata key="CLOCK_TYPE" value="DIGITAL" />\n<Metadata key="PREVIEW_TIME" value="10:08:32" />\n' + AYARLAR + '\n<Scene backgroundColor="#FF000000">\n' + '\n'.join(parcalar) + '\n</Scene>\n</WatchFace>\n')
if not os.path.exists(D + 'preview.png'): Image.open(D + 'cizgiler.png').save(D + 'preview.png')
for i, d in enumerate(('values', 'values-tr')):
    open(f'res/{d}/strings.xml', 'w', encoding='utf-8').write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n' + ''.join(f'<string name="{k}">{v[i]}</string>\n' for k, v in metin.items()) + '</resources>\n')
