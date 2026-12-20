const menu = document.querySelector('button');
const nav = document.querySelector('nav');
function toggle(open) {
  nav.classList.toggle('open', open);
  menu.setAttribute('aria-expanded', String(open));
}
menu.addEventListener('click', () => toggle(!nav.classList.contains('open')));
document.addEventListener('click', e => { if (!menu.contains(e.target)) toggle(false); });
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && nav.classList.contains('open')) {
    toggle(false);
    menu.focus();
  }
});

const filters = document.querySelectorAll('[data-filter]');
for (const filter of filters) filter.onclick = () => {
  filters.forEach(item => item.setAttribute('aria-pressed', String(item === filter)));
  document.querySelectorAll('[data-for]').forEach(tile => {
    tile.hidden = !tile.dataset.for.includes(filter.dataset.filter);
  });
};

const service = document.querySelector('#service');
const place = document.querySelector('#place');
const area = document.querySelector('#area');
const output = document.querySelector('output');
const basis = document.querySelector('#basis');
const money = n => n.toLocaleString('ru-RU');
function estimate() {
  const [rate, ...ranges] = service.selectedOptions[0].dataset.rate.split(',').map(Number);
  const i = place.selectedIndex;
  const j = service.selectedIndex;
  document.querySelector('#meters').hidden = i !== 4;
  let [low, high] = ranges.slice(i*2);
  let note = 'Предварительная оценка. ';
  if (i === 4) {
    if (!area.validity.valid) {
      output.textContent = 'Проверьте площадь';
      basis.textContent = 'Введите целое число от 5 до 2 000 м².';
      return;
    }
    const cost = area.valueAsNumber * rate;
    low = Math.max(ranges[0], Math.round(cost * .9));
    high = cost < ranges[0] ? ranges[0] : Math.round(cost * 1.15);
    note = area.value + ' м² × ' + rate + ' ₽/м². Минимум ' + money(ranges[0]) + ' ₽. ';
  }
  output.textContent = (low === high ? money(low) : money(low) + ' – ' + money(high)) + ' ₽';
  basis.textContent = note + (j === 11 ? 'Первичный аудит. Договор на обслуживание рассчитывается отдельно.' : j === 10 ? 'Только дезинфекция, без ремонта и удаления плесени.' : 'Точную стоимость уточните у специалиста.');
}
function chooseObject() {
  const business = [7,8,11].includes(service.selectedIndex);
  [...place.options].forEach((opt,i) => opt.disabled = business && i < 3);
  if (business && place.selectedIndex < 3) place.selectedIndex = 3;
  estimate();
}
service.onchange = chooseObject;
place.onchange = area.oninput = estimate;
window.addEventListener('pageshow', chooseObject);
chooseObject();

const stories = document.querySelector('.stories');
if (stories) {
  const [prev,next] = document.querySelectorAll('.reviewHead button');
  function update() {
    prev.disabled = stories.scrollLeft < 2;
    next.disabled = stories.scrollLeft + stories.clientWidth >= stories.scrollWidth - 2;
  }
  function slide(direction) {
    stories.scrollBy({left: direction * (stories.children[0].offsetWidth + 18),
      behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth'});
  }
  prev.onclick = () => slide(-1);
  next.onclick = () => slide(1);
  stories.addEventListener('scroll', update);
  window.addEventListener('resize', update);
  update();
}
