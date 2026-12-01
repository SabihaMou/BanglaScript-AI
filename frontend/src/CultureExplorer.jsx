import React, { useState, useEffect } from 'react';
import { ArrowLeft, ArrowRight, BookOpen, CalendarDays, Image as ImageIcon, Lightbulb, Sparkles, Trophy } from 'lucide-react';

// The six illustrations in /public/culture/ are original SVG artwork, not documentary photos.
// Cultural summaries are educational introductions, not archival primary sources.
const TOPICS = [
  {
    id:'pohela-boishakh', icon:'🌺', category:['Festival','উৎসব'], title:['Pohela Boishakh','পহেলা বৈশাখ'],
    summary:['Bengali New Year brings together music, fairs, food and colorful celebrations.','বাংলা নববর্ষে গান, মেলা, খাবার ও রঙিন উৎসবের আয়োজন হয়।'],
    sections:[
      {heading:['A new year in the Bengali calendar','বাংলা বর্ষপঞ্জিতে নতুন বছর'],body:['Pohela Boishakh marks the first day of the Bengali year. In Bangladesh, people welcome the day through gatherings, performances, seasonal food and colorful clothing. Customs vary across families and regions.','পহেলা বৈশাখ বাংলা বছরের প্রথম দিন। বাংলাদেশে মানুষ মিলনমেলা, সাংস্কৃতিক অনুষ্ঠান, মৌসুমি খাবার ও রঙিন পোশাকে দিনটি উদ্‌যাপন করে। পরিবার ও অঞ্চলভেদে রীতিতে পার্থক্য আছে।']},
      {heading:['Art and celebration','শিল্প ও উদ্‌যাপন'],body:['Festive art often features bright colors, animal motifs, masks and handmade decorations. Mangal Shobhajatra, associated with the Faculty of Fine Arts at the University of Dhaka, is a well-known New Year procession.','উৎসবের শিল্পে উজ্জ্বল রং, পশুপাখির মোটিফ, মুখোশ ও হাতে তৈরি সাজসজ্জা দেখা যায়। ঢাকা বিশ্ববিদ্যালয়ের চারুকলা অনুষদের সঙ্গে যুক্ত মঙ্গল শোভাযাত্রা নববর্ষের একটি পরিচিত আয়োজন।']},
      {heading:['What visitors can explore','কী কী আবিষ্কার করবেন'],body:['Look for folk-art motifs, traditional songs, local fairs and regional food. The celebration offers a lively introduction to Bengali cultural expression.','লোকশিল্পের নকশা, ঐতিহ্যবাহী গান, স্থানীয় মেলা ও আঞ্চলিক খাবারের দিকে নজর দিন। এ উৎসব বাঙালির সাংস্কৃতিক প্রকাশের প্রাণবন্ত পরিচয় দেয়।']}
    ],
    facts:[['Pohela Boishakh means the first day of the month of Boishakh.','পহেলা বৈশাখ মানে বৈশাখ মাসের প্রথম দিন।'],['Mangal Shobhajatra was inscribed on UNESCO’s intangible cultural heritage list in 2016.','মঙ্গল শোভাযাত্রা ২০১৬ সালে ইউনেসকোর অপরিমেয় সাংস্কৃতিক ঐতিহ্যের তালিকায় অন্তর্ভুক্ত হয়।']],
    timeline:[['New year','নববর্ষ','First day of the Bengali year','বাংলা বছরের প্রথম দিন'],['Celebrations','উদ্‌যাপন','Music, art, fairs and shared traditions','গান, শিল্প, মেলা ও মিলিত ঐতিহ্য']]
  },
  {
    id:'language-movement',icon:'🏛️',category:['History','ইতিহাস'],title:['Language Movement','ভাষা আন্দোলন'],
    summary:['The movement for Bengali language rights is a defining chapter in Bangladesh’s history.','বাংলা ভাষার অধিকার প্রতিষ্ঠার আন্দোলন বাংলাদেশের ইতিহাসের গুরুত্বপূর্ণ অধ্যায়।'],
    sections:[
      {heading:['Why language mattered','ভাষার অধিকার কেন গুরুত্বপূর্ণ ছিল'],body:['After the partition of British India in 1947, debates over the state language of Pakistan intensified. Bengali speakers in East Bengal demanded recognition for their language in public life and government.','১৯৪৭ সালে ব্রিটিশ ভারত বিভক্ত হওয়ার পর পাকিস্তানের রাষ্ট্রভাষা নিয়ে বিতর্ক তীব্র হয়। পূর্ব বাংলার বাংলাভাষীরা রাষ্ট্রীয় ও জনজীবনে বাংলা ভাষার স্বীকৃতি দাবি করেন।']},
      {heading:['21 February 1952','২১ ফেব্রুয়ারি ১৯৫২'],body:['Students and other demonstrators protested in Dhaka. Police fired on protesters, and several people were killed. Their sacrifice is remembered through Shaheed Minar memorials and annual observances.','ঢাকায় শিক্ষার্থীসহ আন্দোলনকারীরা প্রতিবাদ করেন। পুলিশের গুলিতে কয়েকজন নিহত হন। শহীদ মিনার ও প্রতিবছরের স্মরণানুষ্ঠানের মাধ্যমে তাঁদের আত্মত্যাগকে স্মরণ করা হয়।']},
      {heading:['A global day for languages','বিশ্বজুড়ে মাতৃভাষার দিন'],body:['UNESCO proclaimed 21 February International Mother Language Day in 1999. The day highlights linguistic diversity and the importance of learning and preserving mother tongues.','ইউনেসকো ১৯৯৯ সালে ২১ ফেব্রুয়ারিকে আন্তর্জাতিক মাতৃভাষা দিবস হিসেবে ঘোষণা করে। দিনটি ভাষাগত বৈচিত্র্য এবং মাতৃভাষা শেখা ও সংরক্ষণের গুরুত্ব তুলে ধরে।']}
    ],
    facts:[['21 February is observed as International Mother Language Day.','২১ ফেব্রুয়ারি আন্তর্জাতিক মাতৃভাষা দিবস হিসেবে পালিত হয়।'],['The Shaheed Minar is an important symbol of remembrance.','শহীদ মিনার স্মরণ ও শ্রদ্ধার গুরুত্বপূর্ণ প্রতীক।']],
    timeline:[['1948','১৯৪৮','Language rights protests gathered momentum.','ভাষার অধিকারের আন্দোলন জোরদার হয়।'],['1952','১৯৫২','21 February protests and deaths in Dhaka.','২১ ফেব্রুয়ারি ঢাকায় আন্দোলন ও শহীদ হওয়ার ঘটনা।'],['1956','১৯৫৬','Bengali received recognition as a state language of Pakistan.','বাংলা পাকিস্তানের অন্যতম রাষ্ট্রভাষার স্বীকৃতি পায়।'],['1999','১৯৯৯','UNESCO proclaimed International Mother Language Day.','ইউনেসকো আন্তর্জাতিক মাতৃভাষা দিবস ঘোষণা করে।']]
  },
  {
    id:'nakshi-kantha',icon:'🧵',category:['Textile art','বস্ত্রশিল্প'],title:['Nakshi Kantha','নকশিকাঁথা'],
    summary:['Stories and memories stitched into traditional Bengali quilts.','ঐতিহ্যবাহী কাঁথায় সেলাইয়ের মাধ্যমে গল্প ও স্মৃতির প্রকাশ।'],
    sections:[
      {heading:['A textile tradition','বস্ত্রশিল্পের ঐতিহ্য'],body:['Nakshi Kantha is a form of embroidered quilt associated with Bengal. Traditionally, layers of reused cloth were stitched together, often with running stitches and decorative motifs.','নকশিকাঁথা বাংলার একটি ঐতিহ্যবাহী সূচিকর্মের কাঁথা। প্রচলিতভাবে পুরোনো কাপড়ের স্তর একসঙ্গে সেলাই করে তাতে নকশা ফুটিয়ে তোলা হয়।']},
      {heading:['Motifs with meaning','অর্থবহ নকশা'],body:['Flowers, birds, trees, geometric forms and scenes from daily life can appear in the embroidery. Motifs and styles vary by maker and region; not every pattern has one fixed meaning.','ফুল, পাখি, গাছ, জ্যামিতিক আকৃতি ও দৈনন্দিন জীবনের দৃশ্য কাঁথার নকশায় দেখা যায়। শিল্পী ও অঞ্চলভেদে নকশা বদলায়; প্রতিটি নকশার একটিমাত্র নির্দিষ্ট অর্থ থাকে না।']},
      {heading:['Craft today','আজকের নকশিকাঁথা'],body:['Nakshi Kantha continues as a handmade craft and design inspiration. Contemporary makers adapt traditional stitching to clothing, wall hangings and decorative objects.','নকশিকাঁথা আজও হস্তশিল্প ও নকশার অনুপ্রেরণা। সমসাময়িক শিল্পীরা পোশাক, দেয়ালসজ্জা ও নানা সামগ্রীতে ঐতিহ্যবাহী সেলাই ব্যবহার করেন।']}
    ],facts:[['Running stitch is a common technique in kantha embroidery.','কাঁথার সূচিকর্মে রানিং স্টিচ একটি প্রচলিত কৌশল।'],['A quilt can combine practical reuse with personal storytelling.','একটি কাঁথায় পুরোনো কাপড়ের পুনর্ব্যবহার ও ব্যক্তিগত গল্প একসঙ্গে থাকতে পারে।']]
  },
  {
    id:'rickshaw-art',icon:'🎨',category:['Street art','পথশিল্প'],title:['Rickshaw Art','রিকশাচিত্র'],
    summary:['Colorful painted panels turn everyday transport into moving art.','রঙিন আঁকায় দৈনন্দিন রিকশা হয়ে ওঠে চলমান শিল্পকর্ম।'],
    sections:[
      {heading:['Art on the move','চলমান শিল্প'],body:['Bangladeshi rickshaws are often decorated with painted panels and bright ornamentation. Their designs contribute to the visual character of city streets, especially in Dhaka.','বাংলাদেশের অনেক রিকশায় আঁকা প্যানেল ও উজ্জ্বল অলংকরণ দেখা যায়। বিশেষ করে ঢাকার সড়কের দৃশ্যমান সংস্কৃতিতে এ শিল্পের বিশেষ ভূমিকা আছে।']},
      {heading:['What artists paint','শিল্পীরা কী আঁকেন'],body:['Themes may include flowers, birds, landscapes, cinema-inspired imagery and imaginative scenes. Each workshop and painter can bring a distinctive style.','ফুল, পাখি, প্রকৃতি, চলচ্চিত্র-অনুপ্রাণিত ছবি ও কল্পনাময় দৃশ্য রিকশাচিত্রে দেখা যায়। শিল্পী ও কর্মশালাভেদে নিজস্ব শৈলী তৈরি হয়।']},
      {heading:['Recognized heritage','স্বীকৃত ঐতিহ্য'],body:['In 2023, UNESCO inscribed rickshaws and rickshaw painting in Dhaka on its intangible cultural heritage list, recognizing the associated craftsmanship and cultural practice.','২০২৩ সালে ইউনেসকো ঢাকার রিকশা ও রিকশাচিত্রকে অপরিমেয় সাংস্কৃতিক ঐতিহ্যের তালিকায় অন্তর্ভুক্ত করে; এতে সংশ্লিষ্ট কারুশিল্প ও সাংস্কৃতিক চর্চার স্বীকৃতি মেলে।']}
    ],facts:[['Rickshaw painting blends craft, transport and urban storytelling.','রিকশাচিত্রে কারুশিল্প, যাতায়াত ও শহুরে গল্পের মেলবন্ধন ঘটে।'],['Rickshaws and rickshaw painting in Dhaka were inscribed by UNESCO in 2023.','ঢাকার রিকশা ও রিকশাচিত্র ২০২৩ সালে ইউনেসকোর তালিকাভুক্ত হয়।']]
  },
  {
    id:'alpana',icon:'🪷',category:['Decorative art','অলংকরণশিল্প'],title:['Alpana','আলপনা'],
    summary:['Flowing decorative patterns bring celebrations to life.','নান্দনিক নকশায় উৎসবের পরিবেশ হয়ে ওঠে আরও প্রাণবন্ত।'],
    sections:[
      {heading:['Patterns of celebration','উৎসবের নকশা'],body:['Alpana is a decorative art tradition of Bengal, often drawn on floors or courtyards for festivals and special occasions. Designs may feature flowers, leaves, circles and flowing lines.','আলপনা বাংলার একটি অলংকরণশিল্প। উৎসব ও বিশেষ আয়োজনে মেঝে বা উঠানে আলপনা আঁকা হয়। ফুল, পাতা, বৃত্ত ও প্রবাহমান রেখা এর পরিচিত উপাদান।']},
      {heading:['Materials and techniques','উপকরণ ও কৌশল'],body:['Traditional alpana can use a rice-paste mixture, while modern artists may use paints and other materials. Patterns are often created freehand and adapted to the occasion.','ঐতিহ্যবাহী আলপনায় চালের গুঁড়ার মিশ্রণ ব্যবহার করা হয়; আধুনিক শিল্পীরা রংসহ নানা উপকরণ ব্যবহার করেন। অনেক নকশা হাতে আঁকা হয় এবং অনুষ্ঠান অনুযায়ী বদলায়।']},
      {heading:['A living art form','জীবন্ত শিল্পধারা'],body:['Alpana appears in cultural events, educational institutions and public celebrations. Its visual vocabulary continues to evolve while retaining connections to tradition.','সাংস্কৃতিক অনুষ্ঠান, শিক্ষাপ্রতিষ্ঠান ও জনউৎসবে আলপনা দেখা যায়। ঐতিহ্যের সঙ্গে সংযোগ রেখে এর নকশা ও প্রকাশভঙ্গি ক্রমাগত বদলাচ্ছে।']}
    ],facts:[['Alpana is often made from repeated shapes and symmetrical arrangements.','আলপনায় পুনরাবৃত্ত আকৃতি ও সামঞ্জস্যপূর্ণ বিন্যাস প্রায়ই দেখা যায়।'],['Traditional and modern materials can both be used.','ঐতিহ্যবাহী ও আধুনিক—উভয় ধরনের উপকরণ ব্যবহার করা যায়।']]
  },
  {
    id:'baul-music',icon:'🎶',category:['Folk music','লোকসংগীত'],title:['Baul Music','বাউলসংগীত'],
    summary:['Songs of searching, humanity and spiritual reflection.','মানবতা, আত্মঅন্বেষণ ও আধ্যাত্মিক ভাবনার গান।'],
    sections:[
      {heading:['Who are the Bauls?','বাউল কারা?'],body:['Baul traditions are associated with itinerant singers and spiritual practitioners in Bengal. Their songs often explore the human condition, inner searching and the relationship between people.','বাউল ঐতিহ্য বাংলার ভ্রাম্যমাণ গায়ক ও সাধকদের সঙ্গে যুক্ত। তাঁদের গানে মানুষের জীবন, আত্মঅন্বেষণ ও পারস্পরিক সম্পর্কের ভাবনা প্রকাশ পায়।']},
      {heading:['Instruments and performance','বাদ্যযন্ত্র ও পরিবেশনা'],body:['Baul performances may feature instruments such as the ektara, dotara and duggi. Singing, rhythm and expressive storytelling are central to the tradition.','বাউল পরিবেশনায় একতারা, দোতারা ও ডুগ্গির মতো বাদ্যযন্ত্র ব্যবহৃত হতে পারে। গান, তাল ও ভাবপ্রকাশ এ ধারার গুরুত্বপূর্ণ অংশ।']},
      {heading:['A lasting legacy','দীর্ঘস্থায়ী ঐতিহ্য'],body:['Lalon Shah is among the best-known figures associated with Baul thought and song. UNESCO recognized Baul songs as intangible cultural heritage in 2008, following their earlier proclamation in 2005.','লালন শাহ বাউল ভাবনা ও সংগীতের অন্যতম পরিচিত ব্যক্তিত্ব। ২০০৫ সালের ঘোষণার পর ২০০৮ সালে ইউনেসকো বাউল গানকে অপরিমেয় সাংস্কৃতিক ঐতিহ্য হিসেবে তালিকাভুক্ত করে।']}
    ],facts:[['Ektara literally refers to a one-string instrument.','একতারা বলতে এক তারবিশিষ্ট বাদ্যযন্ত্র বোঝায়।'],['Baul songs were inscribed on UNESCO’s intangible heritage list in 2008.','বাউল গান ২০০৮ সালে ইউনেসকোর অপরিমেয় ঐতিহ্যের তালিকাভুক্ত হয়।']]
  }
];

const QUIZZES = [
  {q:['Which monument remembers the Language Movement?','ভাষা আন্দোলনের স্মৃতিবিজড়িত স্মৃতিস্তম্ভ কোনটি?'],options:[['Shaheed Minar','শহীদ মিনার'],['Lalbagh Fort','লালবাগ কেল্লা'],['Ahsan Manzil','আহসান মঞ্জিল']],answer:0},
  {q:['Which craft uses decorative embroidery on quilts?','কোন শিল্পে কাঁথার ওপর নকশাদার সূচিকর্ম করা হয়?'],options:[['Nakshi Kantha','নকশিকাঁথা'],['Alpana','আলপনা'],['Rickshaw Art','রিকশাচিত্র']],answer:0},
  {q:['Which festival welcomes the Bengali New Year?','বাংলা নববর্ষকে স্বাগত জানায় কোন উৎসব?'],options:[['Pohela Boishakh','পহেলা বৈশাখ'],['Ekushey February','একুশে ফেব্রুয়ারি'],['Nabanna','নবান্ন']],answer:0},
  {q:['Which instrument is associated with Baul music?','কোন বাদ্যযন্ত্র বাউলসংগীতের সঙ্গে যুক্ত?'],options:[['Ektara','একতারা'],['Piano','পিয়ানো'],['Trumpet','ট্রাম্পেট']],answer:0},
  {q:['Which art form decorates floors with patterns?','কোন শিল্পে মেঝেতে নকশা আঁকা হয়?'],options:[['Alpana','আলপনা'],['Rickshaw Art','রিকশাচিত্র'],['Nakshi Kantha','নকশিকাঁথা']],answer:0},
  {q:['Which art form decorates transport in Dhaka?','ঢাকার যানবাহনে কোন শিল্পের রঙিন নকশা দেখা যায়?'],options:[['Rickshaw Art','রিকশাচিত্র'],['Baul Music','বাউলসংগীত'],['Alpana','আলপনা']],answer:0}
];

const tr=(pair,lang)=>pair[lang==='bn'?1:0];
const photoQueries={'pohela-boishakh':'Mangal Shobhajatra Dhaka','language-movement':'Central Shaheed Minar Dhaka','nakshi-kantha':'Nakshi Kantha Bangladesh','rickshaw-art':'Rickshaw painting Dhaka','alpana':'Alpana Bangladesh','baul-music':'Baul musicians Bangladesh'};
const photoLink=id=>'https://commons.wikimedia.org/wiki/Special:MediaSearch?type=image&search='+encodeURIComponent(photoQueries[id]);
function CulturePhoto({topic,lang,photos}){
 const photo=photos[topic.id];
 const [failed,setFailed]=useState(false);
 useEffect(()=>setFailed(false),[topic.id,photo?.src]);
 return <div className="heritage-photo"><img src={photo&&!failed?photo.src:`/culture/${topic.id}.svg`} alt={tr(topic.title,lang)} onError={()=>setFailed(true)} loading="lazy"/><span>{photo&&!failed?(lang==='bn'?'আলোকচিত্র':'Photograph'):(lang==='bn'?'অলংকরণ':'Illustration')}</span></div>;
}
export default function CultureExplorer({lang='en',onQuizComplete}){
 const bn=lang==='bn', t=(en,b)=>bn?b:en;
 const [active,setActive]=useState(null),[fact,setFact]=useState(0),[search,setSearch]=useState(''),[filter,setFilter]=useState('all'),[photos,setPhotos]=useState({}),[year,setYear]=useState(0);
 const [quizIndex,setQuizIndex]=useState(0),[answer,setAnswer]=useState(null),[score,setScore]=useState(0);
 const [order,setOrder]=useState(()=>[0,1,2].sort(()=>Math.random()-.5));
 useEffect(()=>{fetch('/culture/photos.json').then(r=>{if(!r.ok)throw Error();return r.json()}).then(setPhotos).catch(()=>{});},[]);
 const current=TOPICS.find(x=>x.id===active), q=QUIZZES[quizIndex];
 const groups=[['all','All','সব'],['history','History','ইতিহাস'],['art','Arts & crafts','শিল্প'],['festival','Festivals','উৎসব'],['music','Music','সংগীত']];
 const group=x=>x.id==='language-movement'?'history':x.id==='pohela-boishakh'?'festival':x.id==='baul-music'?'music':'art';
 const visible=TOPICS.filter(x=>(filter==='all'||group(x)===filter)&&[...x.title,...x.summary,...x.category].join(' ').toLowerCase().includes(search.trim().toLowerCase()));
 const open=id=>{setActive(id);setFact(0);setYear(0);window.scrollTo({top:0,behavior:'smooth'});};
 const close=()=>{setActive(null);window.scrollTo({top:0,behavior:'smooth'});};
 const pick=i=>{if(answer!==null)return;setAnswer(i);if(i===q.answer){setScore(v=>v+1);onQuizComplete?.();}};
 const next=()=>{if(quizIndex===QUIZZES.length-1){setQuizIndex(0);setScore(0);}else setQuizIndex(v=>v+1);setAnswer(null);setOrder([0,1,2].sort(()=>Math.random()-.5));};
 const credits=topic=><div className="heritage-credit">{photos[topic.id]?<><a href={photos[topic.id].source} target="_blank" rel="noreferrer">{photos[topic.id].title}</a> · {photos[topic.id].artist} · <a href={photos[topic.id].licenseUrl || photos[topic.id].source} target="_blank" rel="noreferrer">{photos[topic.id].license}</a></>:<>{t('Original illustration • ','মৌলিক অলংকরণ • ')}<a href={photoLink(topic.id)} target="_blank" rel="noreferrer">{t('Browse real photographs','আলোকচিত্র দেখুন')}</a></>}</div>;
 return <div className="culture-explorer heritage">
 {!current?<><section className="heritage-banner"><div><span className="heritage-kicker">BANGLASCRIPT / HERITAGE COLLECTION</span><h1>{t('The soul of Bengal','বাংলার প্রাণ')}</h1><p>{t('Six stories of language, art, music and living traditions. Discover the heritage that connects generations.','ভাষা, শিল্প, সংগীত ও জীবন্ত ঐতিহ্যের ছয়টি গল্প। প্রজন্মের বন্ধন আবিষ্কার করুন।')}</p><button onClick={()=>open('language-movement')}>{t('Discover our language story','ভাষার গল্প জানুন')} <ArrowRight size={18}/></button></div><div className="heritage-emblem" aria-hidden="true">বাংলা<span>❋</span></div></section>
 <div className="heritage-toolbar"><div><span className="heritage-kicker">01 / {t('THE COLLECTION','সংগ্রহ')}</span><h2>{t('Explore our culture','আমাদের সংস্কৃতি')}</h2></div><input value={search} onChange={e=>setSearch(e.target.value)} placeholder={t('Search stories…','গল্প খুঁজুন…')} aria-label={t('Search stories','গল্প খুঁজুন')}/></div>
 <div className="heritage-filters">{groups.map(([id,en,b])=><button key={id} aria-pressed={filter===id} onClick={()=>setFilter(id)}>{t(en,b)}</button>)}<small>{visible.length} {t('stories','গল্প')}</small></div>
 <div className="culture-gallery">{visible.map((topic,i)=><article className="culture-tile" key={topic.id}><button className="heritage-card-button" onClick={()=>open(topic.id)}><CulturePhoto topic={topic} lang={lang} photos={photos}/><div className="culture-tile-content"><span className="culture-category">{tr(topic.category,lang)}</span><h2>{tr(topic.title,lang)}</h2><p>{tr(topic.summary,lang)}</p><span className="culture-explore">{t('Explore story','বিস্তারিত দেখুন')} <ArrowRight size={17}/></span></div></button>{credits(topic)}</article>)}</div>{!visible.length&&<p className="heritage-empty">{t('No matching stories. Try another search.','কোনো গল্প পাওয়া যায়নি।')}</p>}
 <section className="culture-quiz pane"><div className="culture-quiz-head"><Trophy size={28}/><div><span className="step">{t('02 / CULTURE QUIZ','সংস্কৃতি কুইজ')}</span><h2>{t('How well do you know Bengal?','বাংলাকে কতটা জানেন?')}</h2></div></div><div className="heritage-quiz-meta"><span>{quizIndex+1} / {QUIZZES.length}</span><span>{t('Score','স্কোর')}: {score}</span></div><progress max={QUIZZES.length} value={quizIndex+(answer!==null?1:0)}/><p className="culture-question">{tr(q.q,lang)}</p><div className="culture-answers">{order.map(i=><button key={i} disabled={answer!==null} className={answer!==null?(i===q.answer?'correct':answer===i?'wrong':''):''} onClick={()=>pick(i)}>{tr(q.options[i],lang)}</button>)}</div>{answer!==null&&<div className="culture-answer-feedback"><strong>{answer===q.answer?t('Correct! +10 points','সঠিক! +১০ পয়েন্ট'):t('Correct answer: ','সঠিক উত্তর: ')+tr(q.options[q.answer],lang)}</strong><button className="small-btn" onClick={next}>{quizIndex===QUIZZES.length-1?t('Play again','আবার খেলুন'):t('Next question','পরের প্রশ্ন')} <ArrowRight size={15}/></button></div>}</section></>:<><button className="culture-back" onClick={close}><ArrowLeft size={17}/>{t('Back to collection','সব সংস্কৃতি দেখুন')}</button><article className="culture-story"><div className="culture-story-hero"><CulturePhoto topic={current} lang={lang} photos={photos}/><div className="culture-story-hero-text"><span className="culture-category">{tr(current.category,lang)}</span><h1>{tr(current.title,lang)}</h1><p>{tr(current.summary,lang)}</p>{credits(current)}</div></div><div className="culture-story-body"><div className="culture-story-main">{current.sections.map((section,i)=><section key={i}><span className="heritage-kicker">0{i+1} /</span><h2>{tr(section.heading,lang)}</h2><p>{tr(section.body,lang)}</p></section>)}{current.timeline&&<section className="heritage-timeline"><h2><CalendarDays size={21}/>{t('Explore the timeline','সময়রেখা')}</h2><div className="heritage-filters">{current.timeline.map((item,i)=><button key={i} aria-pressed={year===i} onClick={()=>setYear(i)}>{tr(item.slice(0,2),lang)}</button>)}</div><p>{tr(current.timeline[year].slice(2,4),lang)}</p></section>}</div><aside className="culture-facts"><div className="culture-facts-title"><Lightbulb size={22}/><h2>{t('Did you know?','জানেন কি?')}</h2></div><p>{tr(current.facts[fact%current.facts.length],lang)}</p><button className="small-btn" onClick={()=>setFact(v=>v+1)}>{t('Another fact','আরেকটি তথ্য')} <Sparkles size={16}/></button><div className="culture-image-note"><a href={photoLink(current.id)} target="_blank" rel="noreferrer">{t('Explore the Wikimedia photo collection','উইকিমিডিয়ার আলোকচিত্র সংগ্রহ')}</a></div></aside></div></article><div className="culture-bottom-actions"><button className="primary" onClick={close}>{t('Explore more culture','আরও সংস্কৃতি আবিষ্কার করুন')} <ArrowRight size={18}/></button></div></>}
 </div>;
}
