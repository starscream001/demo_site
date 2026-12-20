from pathlib import Path
import json,re
base=Path('_source/layout.html').read_text()
rates=[(3000,4000),(4000,5000),(3500,4000),(3500,4000),(3000,4000),(4000,5500),(9000,14000),(5000,8000)]
# slug, heading, photo, tariff, audience, short description, scope, question, answer
items=[
('tarakany', 'Уничтожение тараканов', 0, 0, 'hb', 'Проверим кухню, санузел и места вокруг коммуникаций.', 'Нужно ли разбирать кухонный гарнитур?', 'Не разбирайте гарнитур заранее. Мастер проверит зоны за техникой и у мойки и подскажет, какой доступ понадобится.'),
('klopy', 'Уничтожение клопов', 1, 0, 'hb', 'Осмотрим спальные места в квартирах, общежитиях и гостиницах.', 'Достаточно обработать один диван?', 'Границы обработки определяют после осмотра. Важно проверить и другие спальные места, даже если следы заметны только на диване.'),
('gryzuny', 'Дератизация', 2, 2, 'hb', 'Поможем избавиться от мышей и крыс в доме, подвале или на складе.', 'Как мастер найдёт пути проникновения?', 'Осмотрит вводы коммуникаций, двери и зоны хранения, проверит следы грызунов и покажет, какие щели стоит закрыть.'),
('dezinfekciya', 'Дезинфекция помещений', 3, 1, 'hb', 'Обработаем поверхности в квартире после болезни или в офисе между сменами.', 'Можно заказать обработку только общих зон?', 'Да. Перечислите нужные зоны, например входную группу, кухню и санузлы. Смету уточним по фактическому объёму.'),
('plesen', 'Удаление плесени', 4, 4, 'hb', 'Осмотрим участки с грибком на стенах, потолках и откосах.', 'Входит ли ремонт стены?', 'Обработка от грибка и восстановление отделки — разные работы. До заказа уточните, понадобится ли демонтаж и кто займётся устранением сырости.'),
('zapahi', 'Удаление запахов', 5, 3, 'hb', 'Разберёмся с запахом табака, сырости или животных в помещении.', 'Можно ли оценить стоимость по числу комнат?', 'Да, для первого ориентира. На итог влияют давность запаха, площадь и количество мягкой мебели и текстиля.'),
('klining', 'Клининг после обработки', 6, 5, 'h', 'Согласуем уборку квартиры после дезинфекции с учётом рекомендаций мастера.', 'Когда заказывать уборку?', 'Сначала уточните у проводившего обработку специалиста допустимые сроки для разных поверхностей. По этой информации согласуем выезд.'),
('proizvodstvo', 'Дезинфекция производств', 7, 6, 'b', 'Составим план работ для цехов, складов и производственных линий.', 'Как сократить простой?', 'Дайте график смен и план цехов. Обсудим, можно ли разделить объект на очереди и когда каждую зону получится вернуть в работу.'),
('audit', 'Санитарный аудит', 8, 7, 'b', 'Проверим объект на следы вредителей и плесени, подготовим письменный отчёт.', 'Обработка входит в аудит?', 'Аудит включает осмотр и рекомендации. Если потребуются работы, их объём и цену согласуем отдельно.'),
('dezinsekciya', 'Дезинсекция', 0, 0, 'hb', 'Мастер определит вид насекомых на месте и подберёт обработку.', 'Можно обработать помещение от нескольких видов насекомых?', 'Да, мастер проверит все проблемные зоны и предложит совместимые способы обработки. До начала работ согласует с вами объём и цену.'),
('posle-potopa', 'Обработка после затопления', 4, 1, 'h', 'Оценим последствия протечки и объём дезинфекции пострадавших комнат.', 'Что включено в ориентировочную цену?', 'Указан ориентир для дезинфекции. Удаление плесени, уборка и ремонт в него не входят.'),
('biznes', 'Обслуживание организаций', 8, 7, 'b', 'Обсудим разовый выезд или график профилактики для кафе, офисов и складов.', 'Как рассчитывается регулярное обслуживание?', 'В расчёте показан ориентир за первичный аудит. Стоимость договора зависит от количества объектов, видов работ и периодичности выездов.')]
def rub(v):return f'{v:,}'.replace(',',' ')
messages=json.loads(Path('_source/messages.json').read_text())
def card(i,short=False):
 slug,name,img,r,a,d,*_=items[i]
 if short:return f'<a class="related" href="{slug}.html">{name}<span>↗</span></a>'
 return f'<a class="tile" data-for="{a}" href="{slug}.html"><img loading="lazy" src="sanitary/p{i}.webp" alt=""><h3>{name}</h3><p>{d}</p><strong>{"Аудит " if i==11 else ""}от {rub(rates[r][0])} ₽ <span>↗</span></strong></a>'
def faq(q,a):return f'<details><summary>{q}</summary>{a}</details>'
def build(i):
 home=i is None
 slug,name,img,r,a,d,q,ans=items[0 if home else i]
 unit='Первичный аудит' if r==7 else 'Обработка производства' if r==6 else 'Однокомнатная квартира до 35 м²'
 lo,hi=rates[r]
 quote=f'{rub(lo)}–{rub(hi)} ₽' if r<6 else f'от {rub(lo)} ₽'
 terms='Ориентир для услуги «'+name.lower()+'». Итог зависит от состояния помещения и объёма работ.'
 if home:terms='Пример для обработки от насекомых. По другим услугам смотрите начальные цены в каталоге.'
 if i==10:terms='Только дезинфекция после протечки. Удаление плесени, уборка и ремонт сюда не входят.'
 if r==7:terms='Осмотр объекта и письменный отчёт. Обработка и регулярное обслуживание рассчитываются отдельно.'
 if r==6:terms='Предварительная стоимость разовой обработки. Итог зависит от площади цехов, оборудования и режима доступа.'
 block=''
 if home:
  block='<section class="wrap" id="services"><h2>Что нужно сделать?</h2><div class="tabs">'+''.join(f'<button type="button" data-filter="{key}" aria-pressed="{str(not key).lower()}">{label}</button>' for key,label in [("","Все услуги"),("h","Для дома"),("b","Для бизнеса")])+'</div><div class="catalog">'+''.join(map(card,range(len(items))))+'</div></section>'
 else:
  concern,intro,cta,alt,question,answer=messages[i]
  block=''
 if i==5:
  sources=[("Табачный дым","Проверим текстиль, мебель и покрытия, которые могли впитать дым."),("Домашние животные","Определим, какие участки пола, обивки или ковра требуют обработки."),("Сырость","Проверим следы протечек и участки с плесенью."),("После арендаторов","Осмотрим комнаты и мебель, составим план дезодорации."),("Кухня и холодильник","Проверим, связан ли запах с техникой или отделкой кухни."),("Источник неизвестен","Мастер осмотрит помещение и определит, с чего начать.") ]
  block+='<section class="wrap"><h2>Какой запах вас беспокоит?</h2><div class="sources">'+''.join(f'<details><summary>{k}</summary>{v}<a href="#price">Оценить стоимость →</a></details>' for k,v in sources)+'</div></section>'
 page=base.replace('@unit',unit).replace('@price',quote).replace('@terms',terms).replace('@catalog',block).replace('@extra','' if home else faq(question,answer)+faq(q,ans))
 if not home:
  page=re.sub('<section class="wrap examples".*?</section>','',page,flags=re.S)
  if i==9:page=re.sub('<details><summary>Нужно ли определять.*?</details>','',page)

  if i not in (0,1,9):page=re.sub('<details><summary>Нужно ли определять.*?</details>','',page)
  page=re.sub('<title>.*?</title>',f'<title>{name} в Санкт-Петербурге и Ленобласти | Чистый знак</title>',page)
  page=re.sub('<meta name="description".*?>',f'<meta name="description" content="{name} в Санкт-Петербурге. {d} {ans}">',page)
  price=f'{"Аудит " if i==11 else ""}от {rub(rates[r][0])} ₽'
  first,_,rest=name.partition(" ")
  headline=first+(f' <em>{rest}</em>' if rest else '')
  hero=f"""<div class="focus"><div class="wrap split"><div><div class="location">Санкт-Петербург и Ленобласть</div>
<h1>{headline}</h1><h2>{concern}</h2><p>{intro}</p>
<div class="actions"><a class="btn" href="tel:+78129201360">{cta}</a><a class="btn light" href="#price">Узнать цены</a></div></div>
<figure><img fetchpriority="high" src="sanitary/{slug}.webp" alt="{alt}" width="756" height="500"><a href="#price">{price}<small>Что входит в цену ↗</small></a></figure></div></div>"""
  page=page[:page.index('<div class="hero">')]+hero+page[page.index('<div class="wrap trust">'):]
  page=page.replace('Обсудим вашу задачу?',cta).replace('Сколько стоит обработка?','Оцените стоимость работ')
  page=page.replace('Уточнить цену по телефону',cta)
  page=page.replace('href="#services"','href="index.html#services"').replace('href="#top"','href="index.html"')
  related=sorted([j for j in range(len(items)) if j!=i],key=lambda j:(items[j][3]!=r,not set(items[j][4])&set(a),abs(j-i)))[:3]
  page=page.replace('</main>','<section class="wrap"><h2>Другие услуги</h2><div class="catalog">'+''.join(card(j,True) for j in related)+'</div></section></main>')
 schema={'@context':'https://schema.org','@type':'LocalBusiness','name':'Чистый знак','telephone':'+78129201360','areaServed':['Санкт-Петербург','Ленинградская область']}
 if not home:schema={'@context':'https://schema.org','@type':'Service','name':name,'description':d,'provider':schema,'areaServed':schema['areaServed']}
 page=page.replace('Сколько стоит обработка?', 'Сколько стоят работы?')
 page=page.replace('@schema' ,json.dumps(schema,ensure_ascii=False))
 
 title=re.search('<title>(.*?)</title>',page)[1]
 desc=re.search('name="description" content="(.*?)"',page)[1]
 meta=f'<meta property="og:type" content="website"><meta property="og:locale" content="ru_RU"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">'
 preview='sanitary/preview.jpg' if home else f'sanitary/{slug}.webp'
 meta+=f'<meta property="og:image" content="https://qasite.ru/{preview}"><meta property="og:image:alt" content="{title}"><meta name="twitter:card" content="summary_large_image">'
 page=page.replace('</head>' ,meta+'</head>')
 page=re.sub(r'\n +','\n',page)
 Path(('index'  if home else slug)+'.html').write_text(page)
build(None)
for i in range(len(items)):build(i)
