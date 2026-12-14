const fs = require('fs');
const vm = require('vm');
const keys = ['location','tagline','year','mileage','power','range','galleryLabel','galleryTitle','electricLabel','overviewTitle','overview','drive','body','colour','seats','topSpeed','fuel','batteryLabel','batteryTitle','batteryCapacity','usableCapacity','rangeFull','chargers','conditionLabel','conditionTitle','conditionText','important','disclosures','registration','contactLabel','contactTitle','contactText','call','viber','whatsapp','footer'];
const elements = keys.map(key => ({dataset:{i18n:key}, textContent:''}));
const select = {options:[], value:'', add(o){this.options.push(o)}, addEventListener(type, fn){this.handler=fn}};
const document = {documentElement:{lang:''}, title:'', querySelector(q){return q === '#languageSelect' ? select : q === '#specs' ? this.specs : null}, querySelectorAll(){return elements}, specs:{innerHTML:''}};
const storage = {};
const context = {document, localStorage:{getItem:k => storage[k] || null, setItem:(k,v) => {storage[k]=v}}, Option:function(text,value){this.text=text;this.value=value}};
vm.createContext(context);
vm.runInContext(fs.readFileSync(process.argv[2], 'utf8'), context);
for (const lang of ['cr','ru','tr','sq','en']) {
  select.handler({target:{value:lang}});
  if (document.documentElement.lang !== {cr:'sr-Latn-ME',ru:'ru',tr:'tr',sq:'sq',en:'en'}[lang]) throw new Error(`wrong lang attribute: ${lang}`);
  if (elements.some(el => !el.textContent.trim())) throw new Error(`missing rendered text: ${lang}`);
  if (!document.specs.innerHTML.includes('spec')) throw new Error(`specs absent: ${lang}`);
}
console.log('PASS: switches and renders all five languages');
