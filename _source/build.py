from pathlib import Path
import json,re
base=Path('_source/layout.html').read_text()
# Ориентиры исходного сайта, в рублях. Расценки других служб сюда не входят.
rates=[
 [(3000,4000),(4000,5000),(5000,6500),(6000,9000)],
 [(4000,5000),(4500,6000),(5500,7000),(7000,12000)],
 [(3500,4000),(4000,4500),(4500,5500),(5000,8000)],
 [(3500,4000),(4000,5000),(4500,6000),(6000,10000)],
 [(3000,4000)],
 [(4000,5500),(5000,6500),(6000,8000),(8000,15000)],
 [(9000,14000)],[(5000,8000)]]
# slug, heading, photo, tariff, audience, short description, question, answer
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
('biznes', 'Обслуживание организаций', 8, 7, 'b', 'Обсудим разовый выезд или график профилактики для кафе, офисов и складов.', 'Как рассчитывается регулярное обслуживание?', 'Первичный аудит оценивается отдельно. Стоимость договора зависит от количества объектов, видов работ и периодичности выездов.')]
def rub(v):return f'{v:,}'.replace(',',' ')
messages=json.loads(Path('_source/messages.json').read_text())
def starting(i):
 if i==11:return 'По договору'
 return 'от '+rub(rates[items[i][3]][0][0])+' ₽'

def tariff(i):
 r=items[i][3]
 labels=['1-комнатная до 35 м²','2-комнатная до 50 м²','3-комнатная до 75 м²','Дом, офис или склад']
 rows=[(label,f'{rub(low)}–{rub(high)} ₽') for label,(low,high) in zip(labels,rates[r])]
 notes=[
 'Цена за квартиру. Влияют количество очагов и доступ к зонам за мебелью и техникой.',
 'Цена за квартиру. На объём работ влияют число спальных мест и состояние мебели.',
 'Разовая дератизация. Учитываем площадь и доступ к подвалу. Регулярный контроль рассчитываем отдельно.',
 'Цена за одну обработку. Учитываем количество помещений и тип поверхностей.',
 'Мастер измерит поражённые участки стен, откосов или потолка. Зачистку и демонтаж обсудим отдельно. Ремонт в цену не входит.',
 'Цена за помещение. Учитываем источник запаха и количество текстиля. Химчистка в стоимость не входит.',
 'Уборка после обработки. Стоимость зависит от площади и списка поверхностей. Объём уборки согласуем с учётом рекомендаций мастера.',
 'Стоимость одного выезда зависит от площади цехов, режима доступа и перечня оборудования.',
 'Осмотр одного объекта и письменный отчёт. Обработка в стоимость аудита не входит.',
 'Цена за квартиру. Вид насекомых определит мастер. Если нужна комплексная обработка, её стоимость согласуем заранее.',
 'Показан минимум для дезинфекции. Учитываем площадь пострадавших зон. Осушение, ремонт и удаление плесени в эту сумму не входят.',
 'Для договора важны количество адресов, площадь, состав работ и частота визитов. Стоимость аудита указана отдельно от абонентской платы.'
 ]
 if i==4:rows=[('Минимальный заказ',starting(i)),('Площадь поражения, м²','По осмотру')]
 if i==7:rows=[('Разовая обработка',starting(i)),('Несколько цехов','По смете')]
 if i==8:rows=[('Аудит объекта',starting(i)),('Несколько адресов','По смете')]
 if i==10:rows=[('Дезинфекция после протечки',starting(i)),('Объём работ, м²','По осмотру')]
 if i==11:rows=[('Регулярное обслуживание','По договору'),('Первичный аудит',starting(8))]
 return '<dl>'+''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k,v in rows)+'</dl><p>'+notes[i]+'</p>'

def price_list(i):
 if i is not None:return '<div class="ratebox">'+tariff(i)+'</div>'
 def column(indices):
  return '<div class="ratebox">'+''.join(f'<details><summary>{items[j][1]}<span>{starting(j)}</span></summary>{tariff(j)}</details>' for j in indices)+'</div>'
 return '<div class="rateColumns">'+column([0,1,9,2,3,4])+column([5,6,10,7,8,11])+'</div>' 

def card(i,short=False):
 slug,name,img,r,a,d,*_=items[i]
 if short:return f'<a class="related" href="{slug}.html">{name}<span>↗</span></a>'
 return f'<a class="tile" data-for="{a}" href="{slug}.html"><img loading="lazy" src="sanitary/p{i}.webp" alt=""><h3>{name}</h3><p>{d}</p><strong>{starting(i)} <span>↗</span></strong></a>'
def faq(q,a):return f'<details><summary>{q}</summary>{a}</details>'
def build(i):
 home=i is None
 slug,name,img,r,a,d,q,ans=items[0 if home else i]
 block=''
 if home:
  block='<section class="wrap" id="services"><h2>Что нужно сделать?</h2><div class="tabs">'+''.join(f'<button type="button" data-filter="{key}" aria-pressed="{str(not key).lower()}">{label}</button>' for key,label in [("","Все услуги"),("h","Для дома"),("b","Для бизнеса")])+'</div><div class="catalog">'+''.join(map(card,range(len(items))))+'</div></section>'
 else:
  concern,intro,cta,alt,question,answer=messages[i]
  block=''
 if i==5:
  sources=[("Табачный дым","Проверим текстиль, мебель и покрытия, которые могли впитать дым."),("Домашние животные","Определим, какие участки пола, обивки или ковра требуют обработки."),("Сырость","Проверим следы протечек и участки с плесенью."),("После арендаторов","Осмотрим комнаты и мебель, составим план дезодорации."),("Кухня и холодильник","Проверим, связан ли запах с техникой или отделкой кухни."),("Источник неизвестен","Мастер осмотрит помещение и определит, с чего начать.") ]
  block+='<section class="wrap"><h2>Какой запах вас беспокоит?</h2><div class="sources">'+''.join(f'<details><summary>{k}</summary>{v}<a href="#price">Оценить стоимость →</a></details>' for k,v in sources)+'</div></section>'
 page=base.replace('@tariffs',price_list(i)).replace('@catalog',block).replace('@extra','' if home else faq(question,answer)+faq(q,ans))
 if not home:
  page=re.sub('<section class="wrap examples".*?</section>','',page,flags=re.S)
  if i==9:page=re.sub('<details><summary>Нужно ли определять.*?</details>','',page)

  if i not in (0,1,9):page=re.sub('<details><summary>Нужно ли определять.*?</details>','',page)
  page=re.sub('<title>.*?</title>',f'<title>{name} в Санкт-Петербурге и Ленобласти | Чистый знак</title>',page)
  page=re.sub('<meta name="description".*?>',f'<meta name="description" content="{name} в Санкт-Петербурге. {d} {ans}">',page)
  price=starting(i)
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
