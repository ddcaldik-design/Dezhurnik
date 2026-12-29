#Персонажи и их спрайты.
#Спрайты лежат в game/images/characters/
default gg_name = "ГГ"

#Персонажи
define gg        = Character("[gg_name]", color="#7fd1ff")
define onitaiger = Character("Мисс Онитайгер", color="#ff8fc7", what_prefix="{cps=12}", what_suffix="{/cps}")# медленно: её текст печатается со скоростью 12 символов в секунду.
define artemka   = Character("Артемка", color="#9ad17a")
define dambo     = Character("Дамбо", color="#e0b35a")
define farabi    = Character("Фараби", color="#b0b0b0")
define opusina   = Character("Опусина", color="#f4a261")
define sitriya   = Character("Ситрия", color="#ff6b6b")
define mama      = Character("Мама", color="#d4a5a5")
define ketrin    = Character("Кэтрин Рейчел", color="#e9c46a")
define prolicd   = Character("Процид", color="#8ecae6")
define akerke    = Character("Айкерке", color="#80ed99")
define ersabai   = Character("Ерсабай", color="#48cae4")
define bufet     = Character("Буфетчица", color="#f4c2a1")
define chuvak    = Character("Чувак", color="#adb5bd")
define lover_m   = Character("Он", color="#c9a227")
define lover_f   = Character("Она", color="#e63946")
define lilima    = Character("Лилима", color="#c77dff")
define siube     = Character("Сьюб", color="#ffd60a")
define crowd     = Character("Толпа", color="#999999")
define golub     = Character("Голубь-человек", color="#6c8ebf")
define ouji      = Character("Оуджи", color="#bde0fe")
define incel     = Character("Инцел", color="#a7c957")

#Спрайты
image gg def = "images/characters/gg_def.png"

image gg2 def = "images/characters/gg2_def.png"

image onitaiger def = "images/characters/onitaiger_def.png"

image artemka def = "images/characters/artemka_def.png"
image artemka dum = "images/characters/artemka_dum.png"
image artemka xitr = "images/characters/artemka_xitr.png"
image artemka zov = "images/characters/artemka_zov.png"

image dambo def = "images/characters/dambo_def.png"
image dambo chort = "images/characters/dambo_chort.png"
image dambo rad = "images/characters/dambo_rad.png"

image farabi def = "images/characters/farabi_def.png"
image farabi zloy = "images/characters/farabi_zloy.png"
image farabi zlye = "images/characters/farabi_zlye.png"

image opusina def = "images/characters/opusina_def.png"
image opusina radost = "images/characters/opusina_radost.png"
image opusina zlou = "images/characters/opusina_zlou.png"

image sitriya def = "images/characters/sitriya_def.png"
image sitriya cmeh = "images/characters/sitriya_cmeh.png"
image sitriya necmeh = "images/characters/sitriya_necmeh.png"

image ketrin def = "images/characters/ketrin_def.png"
image ketrin voproc = "images/characters/ketrin_voproc.png"
image ketrin zloya = "images/characters/ketrin_zloya.png"

image prolicd def = "images/characters/prolicd_def.png"

image akerke def = "images/characters/akerke_def.png"
image akerke zloy = "images/characters/akerke_zloy.png"

image ersabai def = "images/characters/ersabai_def.png"
image ersabai vctrecha = "images/characters/ersabai_vctrecha.png"
image ersabai vctrecha2 = "images/characters/ersabai_vctrecha2.png"

image chuvak def = "images/characters/chuvak_def.png"

image flower def = "images/characters/flower_def.png"
image flower mertv = "images/characters/flower_mertv.png"
image flower polit = "images/characters/flower_polit.png"

image lubovniki def = "images/characters/lubovniki_def.png"
image lubovniki grust = "images/characters/lubovniki_grust.png"
image lubovniki vesel = "images/characters/lubovniki_vesel.png"
image lubovniki zlie = "images/characters/lubovniki_zlie.png"

image lilima def = "images/characters/lilima_def.png"
image lilima happy = "images/characters/lilima_happy.png"
image lilima sad = "images/characters/lilima_sad.png"

image siube def = "images/characters/siube_def.png"
image siube chmo = "images/characters/siube_chmo.png"
image siube samso = "images/characters/siube_samso.png"

image golub def = "images/characters/golub_def.png"

image ouji def = "images/characters/ouji_def.png"
image ouji happy = "images/characters/ouji_happy.png"
image ouji plach = "images/characters/ouji_plach.png"
image ouji sing = "images/characters/ouji_sing.png"

image incel def = "images/characters/incel_def.png"
image incel def1 = "images/characters/incel_def1.png"
image incel def2 = "images/characters/incel_def2.png"
image incel def3 = "images/characters/incel_def3.png"
image incel def4 = "images/characters/incel_def4.png"

#фоны

image bg hall     = Solid("#3b3f58")
image bg street   = "images/bg/ulica.jpg"   # улица 
image bg college  = "images/bg/college.jpg" # екеб
image bg temno    = "images/bg/temno.jpg"   
image bg kover    = "images/bg/kover.jpg"   

image bg missnigi    = "images/bg/missnigi.jpg"      # коридор 1 этажа (задача 1.1)
image bg komnatatigi = "images/bg/komnatatigi.jpg"   # учительская (задача 1.1)
image bg hay         = "images/bg/hay.jpg"           # коридор 2 этажа (задача 1.2)
image bg hay2        = "images/bg/hay2.jpg"          # коридор 2 этажа (задача 2.2)
image bg hay3        = "images/bg/hay3.jpg"          # кабинет на 2 этаже (задача 3.2)
image bg pulcc       = "images/bg/pulcc.jpg"         # фон мини-игры «Документы» (задача 1.2)
image bg koridor3    = "images/bg/koridor3.jpg"      # коридор 3 этажа (задача 1.3)
image bg podval      = "images/bg/podval.jpg"        # подвал (задача 1.3)
image bg koridor4    = "images/bg/koridor4.jpg"      # коридор 4 этажа (задача 1.4)
image bg stolovaya   = "images/bg/stolovaya.jpg"     # столовая (задача 2.2)
image bg tualet      = "images/bg/tualet.jpg"        # туалет (задача 2.2)
image bg divany      = "images/bg/divany.jpg"        # диваны на 3 этаже (задача 2.3)
image bg koridor4b   = "images/bg/koridor4b.jpg"     # тихий коридор 4 этажа (задача 2.4)
image bg dopros      = "images/bg/dopros.jpg"        # «редакция» газеты (задача 2.1)
image bg kabinet_bio = "images/bg/kabinet_bio.jpg"   # кабинет биологии (задача 3.3)
image bg holl        = "images/bg/holl.jpg"          # холл 1 этажа (задача 4.1)
image bg lestnica    = "images/bg/lestnica.jpg"      # лестница (задача 4.2)
image bg ulica       = "images/bg/ulica.jpg"         # улица (задача 4.3)
image bg kompklass   = "images/bg/kompklass.jpg"     # компьютерный класс (задача 4.4)
