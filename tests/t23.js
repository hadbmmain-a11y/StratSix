/* StratSix Test Simulator · Test 23 · Speaking module Mock 4. Original content. */
(window.BS_TESTS = window.BS_TESTS || {})[23] = {
n:23, title:"Mock test",

reading:{
m1:[
 {t:"cw", text:"Quinoa has been grown in the Andes for thousands of years. The plant can survive frost, strong sun and poor soil, which makes it well suited to the high plains. Its seeds are covered in a bitter natural coating that protects them from birds and insects. Before cooking, farmers wash the seeds carefully in water to remove this bitter taste."},
 {t:"dl", doc:{kind:"notice", title:"Company Laptops · Software Update", body:"<p>All company laptops will receive an important security update on <b>Thursday night</b>. Please leave your laptop <b>switched on and connected to power</b> when you go home on Thursday.</p><p>The update may take up to two hours. If your laptop is turned off, the update will start automatically the next time you log in, which may delay the start of your workday.</p>"}, qs:[
  {q:"What are employees asked to do on Thursday?", o:["Leave their laptops on and plugged in","Take their laptops home","Install the update themselves","Turn off their laptops early"], why:"“Leave your laptop switched on and connected to power.”"},
  {q:"What will happen if an employee turns off their laptop?", o:["The update will start when they next log in.","The laptop will stop working.","The update will be canceled.","IT will collect the laptop."], why:"“The update will start automatically the next time you log in.”"}
 ]},
 {t:"dl", doc:{kind:"email", from:"Club de Lectura Las Páginas", to:"Members", subject:"Next meeting and a change of place", body:"<p>Dear readers,</p><p>Our next meeting will be on <b>Wednesday, August 6, at 7:00 p.m.</b> We will discuss the novel <i>The Shadow of the Salt Flats</i>. Since our usual café is closed for renovation, we will meet at the cultural center on Avenida Busch, Room 2.</p><p>Please finish the book before the meeting, and bring one question for the group. New members are always welcome, so feel free to invite a friend.</p><p>Happy reading,<br>Mónica</p>"}, qs:[
  {q:"Why will the meeting take place in a different location?", o:["The usual café is being renovated.","The group has grown too large.","The cultural center is cheaper.","The author will visit."], why:"“Our usual café is closed for renovation.”"},
  {q:"What should members bring to the meeting?", o:["A question for the group","A copy of a new book","Food to share","A written review"], why:"“Bring one question for the group.”"},
  {q:"What does Mónica say about new members?", o:["They are welcome to join.","They must register first.","They should read two books.","They cannot attend this meeting."], why:"“New members are always welcome.”"}
 ]},
 {t:"ap", doc:{kind:"passage", title:"The Coffee Plant’s Long Journey", body:"<p>Coffee is one of the most popular drinks in the world, but the plant it comes from has a surprisingly short history as a crop. Wild coffee plants grew in the forests of Ethiopia, and according to a popular legend, a goat herder noticed that his animals became unusually energetic after eating the red berries.</p><p>Whatever its true origin, by the fifteenth century coffee was being grown and drunk in Yemen, across the Red Sea. Religious scholars drank it to stay awake during long nights of prayer. From there, coffee houses spread to cities such as Cairo and Istanbul, where people gathered to talk, play games and listen to music. Some rulers tried to close them, fearing that they encouraged political discussion.</p><p>For a long time, Yemen controlled the trade and did not allow fertile seeds to leave the country. Eventually, however, plants were taken to India, then to Indonesia by the Dutch, and later to the Caribbean and South America. Today, Brazil is the largest producer of coffee in the world, and most coffee is grown thousands of kilometers from the forests where it began.</p>"}, qs:[
  {q:"What is the passage mainly about?", o:["How coffee spread from Africa to the rest of the world","How to grow coffee in Brazil","Why goats eat coffee berries","How coffee houses were designed"], why:"The passage traces coffee from Ethiopia to its global spread."},
  {q:"Why did religious scholars in Yemen drink coffee?", o:["To stay awake while praying","To improve their health","Because it was cheaper than tea","To celebrate religious holidays"], why:"They “drank it to stay awake during long nights of prayer.”"},
  {q:"Why did some rulers try to close coffee houses?", o:["They worried people discussed politics there.","Coffee was too expensive.","The coffee houses were too noisy.","They wanted to sell coffee themselves."], why:"They feared coffee houses “encouraged political discussion.”"},
  {q:"The word “fertile” in the passage is closest in meaning to", o:["able to grow","expensive","dry","roasted"], why:"Yemen did not allow seeds that could grow to leave."},
  {q:"What can be inferred about Yemen’s rule on seeds?", o:["It was meant to stop other countries from growing coffee.","It helped coffee spread quickly.","It was introduced by the Dutch.","It applied only to Brazil."], why:"By keeping fertile seeds inside, Yemen “controlled the trade.”"}
 ]}
],
up:[
 {t:"cw", text:"The phenomenon of groupthink occurs when the desire for harmony within a team overrides a realistic evaluation of alternatives. Members suppress their doubts in order to avoid conflict, and dissenting opinions are quietly discouraged. Historians have attributed several disastrous political decisions to this process, which is why organizations sometimes appoint a person whose explicit role is to challenge the prevailing view."},
 {t:"dl", doc:{kind:"schedule", title:"Language Exchange Café · Weekly Tables", body:"<table><thead><tr><th>Day</th><th>Time</th><th>Languages</th><th>Level</th></tr></thead><tbody><tr><td>Monday</td><td>19:00–20:30</td><td>Spanish–English</td><td>All levels</td></tr><tr><td>Wednesday</td><td>19:00–20:30</td><td>Spanish–French</td><td>Intermediate+</td></tr><tr><td>Friday</td><td>18:00–19:30</td><td>Spanish–English</td><td>Advanced only</td></tr><tr><td>Saturday</td><td>11:00–12:30</td><td>Spanish–Portuguese</td><td>All levels</td></tr></tbody></table><p>Each participant must buy one drink. Tables are limited to 12 people; arrive early to secure a place.</p>"}, qs:[
  {q:"A beginner in English wants to practice. Which day should he choose?", o:["Monday","Friday","Wednesday","Saturday"], why:"Monday’s English table is for all levels; Friday is advanced only."},
  {q:"What can be inferred about the Friday table?", o:["Some English learners will not be able to join it.","It is the longest session of the week.","Participants do not need to buy a drink.","It is held in the morning."], why:"It is for “Advanced only,” so lower-level learners cannot join."}
 ]},
 {t:"dl", doc:{kind:"post", author:"Cooperativa de Transporte Illampu", meta:"Posted Thursday", body:"<p>Dear passengers: because of the road repairs on the highway to Achacachi, our buses will take an <b>alternative route</b> from next Monday until further notice. The journey will take about 40 minutes longer.</p><p>To compensate, the first bus will leave at 5:30 a.m. instead of 6:00 a.m. Ticket prices will not change. We apologize for the inconvenience and thank you for your patience.</p>"}, qs:[
  {q:"Why are the buses changing their route?", o:["The usual highway is being repaired.","There are more passengers.","The company bought new buses.","The government changed the rules."], why:"“Because of the road repairs on the highway to Achacachi.”"},
  {q:"Why will the first bus leave earlier?", o:["To make up for the longer journey","To avoid traffic in the city","Because passengers asked for it","Because tickets are cheaper in the morning"], why:"“To compensate” for the longer trip, the first bus leaves at 5:30."},
  {q:"The phrase “until further notice” in the post is closest in meaning to", o:["until the company announces a change","for one week only","forever","until next Monday"], why:"The new route continues until the company says otherwise."}
 ]},
 {t:"ap", doc:{kind:"passage", title:"Why Some Cities Thrive After Disaster", body:"<p>When a major earthquake, flood or fire strikes a city, the immediate damage is often measured in buildings destroyed and lives lost. Yet historians and economists have long been puzzled by a striking pattern: some cities recover within a decade and even emerge stronger, while others never regain their former size or prosperity. The physical scale of the destruction, it turns out, is a surprisingly poor predictor of which path a city will follow.</p><p>One influential line of research emphasizes social connections. A study of communities affected by disasters in Japan, India and the United States found that neighborhoods with dense networks of local organizations, from sports clubs to religious groups, rebuilt faster than those with comparable damage but weaker ties. Residents in well-connected areas shared information about aid, helped each other clear debris and, crucially, were more likely to stay rather than move away. Their presence encouraged businesses to reopen, which in turn persuaded others to return.</p><p>Other researchers stress the role of a city’s economic function before the disaster. San Francisco recovered rapidly after the 1906 earthquake partly because it remained the main port and financial center of the region; there was little reason for trade to relocate. By contrast, cities that were already declining before disaster struck often found that destruction simply accelerated existing trends. These perspectives are not mutually exclusive. The evidence suggests that recovery depends on a combination of social and economic foundations, which is why planners increasingly argue that preparing for disaster involves strengthening communities long before the ground starts to shake.</p>"}, qs:[
  {q:"According to paragraph 1, what has puzzled historians and economists?", o:["Cities with similar damage recover in very different ways.","Disasters are becoming more frequent.","Buildings are harder to measure than lives.","Most cities never recover from disasters."], why:"“Some cities recover … while others never regain their former size,” regardless of the scale of destruction."},
  {q:"According to paragraph 2, why did well-connected neighborhoods rebuild faster?", o:["Residents supported each other and tended to stay.","They received more money from the government.","Their buildings were less damaged.","They had more businesses before the disaster."], why:"Residents shared information, helped each other and “were more likely to stay.”"},
  {q:"Why does the author mention San Francisco?", o:["To illustrate how a city’s economic role can support recovery","To show that earthquakes destroy ports","To give an example of a city that never recovered","To compare Japan with the United States"], why:"It “remained the main port and financial center,” so trade did not move away."},
  {q:"The phrase “mutually exclusive” in the passage is closest in meaning to", o:["impossible to be true at the same time","based on the same evidence","equally important","proven wrong"], why:"The two explanations can both be true."},
  {q:"What can be inferred about the author’s view of disaster preparation?", o:["It should include building strong communities in advance.","It is mainly about stronger buildings.","It is impossible for declining cities.","It should focus only on economic growth."], why:"Preparing “involves strengthening communities long before the ground starts to shake.”"}
 ]}
],
down:[
 {t:"cw", text:"Llamas are animals that live in the Andes. They are strong and can carry heavy bags for long distances in the mountains. People also use their soft wool to make warm clothes. Llamas usually live in groups. They are calm animals, but if they feel angry or afraid, they can spit at other animals or people."},
 {t:"dl", doc:{kind:"notice", title:"Computer Room", body:"<p>The computer room is open from <b>8:00 a.m. to 6:00 p.m.</b></p><p>Please do not eat or drink near the computers. Print up to 10 pages free each day.</p>"}, qs:[
  {q:"When does the computer room close?", o:["At 6:00 p.m.","At 8:00 a.m.","At 10:00 p.m.","At noon"], why:"It is open “from 8:00 a.m. to 6:00 p.m.”"},
  {q:"How many pages can people print for free?", o:["Up to 10 a day","Up to 6 a day","As many as they want","None"], why:"“Print up to 10 pages free each day.”"}
 ]},
 {t:"dl", doc:{kind:"email", from:"Señora Rojas", to:"Parents of Grade 4", subject:"Field trip to the zoo", body:"<p>Dear parents,</p><p>Next Tuesday, Grade 4 will visit the city zoo. We will leave school at 8:30 a.m. and come back at 1:00 p.m.</p><p>Please give your child a packed lunch and a bottle of water. The trip costs 20 bolivianos. Please send the money by Friday.</p><p>Thank you,<br>Mrs. Rojas</p>"}, qs:[
  {q:"Where will the students go?", o:["To the zoo","To a museum","To a park","To a farm"], why:"“Grade 4 will visit the city zoo.”"},
  {q:"What should children take?", o:["A packed lunch and water","A camera","Money for food","A book"], why:"“Please give your child a packed lunch and a bottle of water.”"},
  {q:"When should parents send the money?", o:["By Friday","On Tuesday","After the trip","By Monday"], why:"“Please send the money by Friday.”"}
 ]},
 {t:"ap", doc:{kind:"passage", title:"The Salt Desert", body:"<p>The Salar de Uyuni in Bolivia is the largest salt flat in the world. It covers more than ten thousand square kilometers. Thousands of years ago, there was a big lake here. When the water dried, it left a thick white layer of salt.</p><p>The salt flat is very flat and very bright. In the rainy season, a thin layer of water covers the salt. Then the ground becomes like a giant mirror, and it reflects the sky and clouds. Many tourists come to take photos of this amazing view.</p><p>Under the salt, there is a lot of a metal called lithium. Lithium is used in batteries for phones and electric cars. Because of this, many countries are interested in the Salar de Uyuni.</p>"}, qs:[
  {q:"What is the passage mainly about?", o:["A large salt flat in Bolivia","How to make salt","Electric cars","The rainy season in Bolivia"], why:"The passage describes the Salar de Uyuni."},
  {q:"How was the salt flat formed?", o:["A lake dried up.","The sea moved away.","A volcano erupted.","People brought salt."], why:"“When the water dried, it left a thick white layer of salt.”"},
  {q:"What happens in the rainy season?", o:["The ground looks like a mirror.","The salt disappears.","Tourists cannot visit.","The lake becomes very deep."], why:"“The ground becomes like a giant mirror.”"},
  {q:"The word “reflects” in the passage is closest in meaning to", o:["shows an image of","hides","heats","breaks"], why:"The water shows an image of the sky."},
  {q:"Why are many countries interested in the salt flat?", o:["It contains lithium.","It has many tourists.","It has good farmland.","It has fresh water."], why:"“Under the salt, there is a lot of … lithium.”"}
 ]}
]
},

listening:{
m1:[
 {t:"cr", line:"W: Have you been to the new shopping center yet?", o:["Yes, I went on Saturday. It’s huge.","Shopping is expensive.","It’s on Avenida Banzer.","I went to the cinema."], why:"A yes/no question. Answering with experience fits."},
 {t:"cr", line:"M: What time should we leave for the airport?", o:["Around six, to avoid the traffic.","It’s a big airport.","My flight is to Lima.","By taxi."], why:"“What time” asks for a time."},
 {t:"cr", line:"W: The heating in my apartment isn’t working.", o:["Have you told the building manager?","My apartment is warm.","It’s winter now.","I work in the building."], why:"She reports a problem. Suggesting an action fits."},
 {t:"cr", line:"M: How do you like your new neighborhood?", o:["It’s quiet, and the neighbors are friendly.","Near the river.","Since March.","By bus."], why:"“How do you like” asks for an opinion."},
 {t:"cr", line:"W: Would you help me carry these chairs upstairs?", o:["Of course. How many are there?","They’re wooden chairs.","I carried them yesterday.","Upstairs is the office."], why:"A request. Agreeing and asking a detail fits."},
 {t:"cr", line:"M: Why did you choose this university?", o:["It has an excellent engineering program.","Four years ago.","It’s in Cochabamba.","In the city center."], why:"“Why” asks for a reason. The program is the clearest reason."},
 {t:"cr", line:"W: I’m so nervous about my job interview tomorrow.", o:["You’ll be fine. You’re well prepared.","My interview was last week.","It’s at ten o’clock.","The job is in sales."], why:"She expresses worry. Reassuring her fits."},
 {t:"cr", line:"M: Should we order pizza or cook something?", o:["Let’s cook. We have plenty of vegetables.","I cooked yesterday.","Pizza is Italian.","Yes, we should."], why:"A choice question. Choosing with a reason fits."},
 {t:"conv", setting:"Listen to a conversation between a student and an employee at the sports center.", lines:[
  "W: Hi. I’d like to sign up for the volleyball team.",
  "M: Great. The team trains on Mondays and Thursdays at six. Do you have a medical certificate?",
  "W: No. Do I need one?",
  "M: Yes, for all team sports. You can get one free at the student health center. It takes about a day.",
  "W: OK. Can I still come to training on Monday?",
  "M: You can watch, but you can’t play until we have the certificate."], qs:[
  {q:"What does the student need before she can play?", o:["A medical certificate","A team uniform","A membership card","Permission from her professor"], why:"“Do you have a medical certificate? … Yes, for all team sports.”"},
  {q:"What can the student do at Monday’s training if she has no certificate?", o:["Only watch","Play in a practice game","Train with a coach alone","Nothing; she cannot enter"], why:"“You can watch, but you can’t play.”"}
 ]},
 {t:"conv", setting:"Listen to a conversation between two friends.", lines:[
  "W: I’m thinking of learning to drive this year.",
  "M: Good idea. Are you going to take lessons at a driving school?",
  "W: I was going to ask my dad to teach me. It’s cheaper.",
  "M: That can work, but my dad taught me, and we argued every time. Also, the driving school teaches you exactly what the examiners look for.",
  "W: Hmm. Maybe I could take a few lessons at a school and practice with my dad between them.",
  "M: That sounds like the best of both."], qs:[
  {q:"Why did the woman plan to learn with her father?", o:["It would cost less.","He is a driving instructor.","There is no driving school nearby.","Her friend recommended it."], why:"“I was going to ask my dad to teach me. It’s cheaper.”"},
  {q:"What does the woman finally decide?", o:["To combine lessons at a school with practice with her father","To learn only with her father","To learn only at a driving school","To wait until next year"], why:"“Maybe I could take a few lessons at a school and practice with my dad.”"}
 ]},
 {t:"ann", setting:"Listen to an announcement in an office building.", lines:[
  "W: Good morning, everyone. This is a reminder that the fire drill planned for today will take place at eleven a.m. When you hear the alarm, please leave the building using the stairs, not the elevators, and meet in the parking lot across the street. Floor wardens will check that everyone has left. The drill should take about fifteen minutes, so please plan your meetings accordingly."], qs:[
  {q:"What will happen at eleven a.m.?", o:["A fire drill","A staff meeting","An elevator inspection","A real emergency"], why:"“The fire drill … will take place at eleven a.m.”"},
  {q:"Where should employees go when they hear the alarm?", o:["To the parking lot across the street","To the elevators","To the top floor","To the reception desk"], why:"“Meet in the parking lot across the street.”"}
 ]},
 {t:"talk", setting:"Listen to part of a talk in a zoology class.", lines:[
  "M: Today we’re going to talk about dolphins and how they communicate. Dolphins make many different sounds: clicks, whistles and pulses. The clicks are mainly used for echolocation, finding objects and food. But the whistles seem to be used for social communication.",
  "M: Here’s something remarkable. Each bottlenose dolphin develops its own unique whistle when it’s young, called a signature whistle. Other dolphins use it to identify that individual, a bit like a name. In experiments, when researchers played a recording of a dolphin’s signature whistle, its relatives responded much more strongly than unrelated dolphins did.",
  "M: Even more interesting, dolphins sometimes copy another dolphin’s signature whistle, which suggests they might be calling each other by name. We have to be careful, though. We don’t know whether dolphins understand these whistles the way we understand names. But they show that dolphin communication is more complex than we once thought."], qs:[
  {q:"What is the talk mainly about?", o:["How dolphins use sounds, especially signature whistles","How dolphins find food in deep water","Why dolphins live in groups","How scientists record ocean sounds"], why:"The professor explains dolphin sounds and signature whistles."},
  {q:"What are dolphin clicks mainly used for?", o:["Finding objects and food","Calling relatives","Showing fear","Attracting partners"], why:"“The clicks are mainly used for echolocation, finding objects and food.”"},
  {q:"What did the experiment with recordings show?", o:["Relatives reacted more strongly to a dolphin’s whistle.","All dolphins ignored the recordings.","Dolphins could not hear recorded sounds.","Unrelated dolphins reacted more strongly."], why:"“Its relatives responded much more strongly than unrelated dolphins did.”"},
  {q:"Why does the professor say “We have to be careful”?", o:["It is not certain that dolphins understand whistles like names.","Dolphins can be dangerous to researchers.","The experiments were not done correctly.","Recordings can harm dolphins."], why:"“We don’t know whether dolphins understand these whistles the way we understand names.”"}
 ]}
],
up:[
 {t:"cr", line:"W: I thought you said the restaurant took reservations.", o:["It used to, but they changed the policy.","I said it yesterday.","The restaurant is near.","They took my coat."], why:"She questions a fact. Explaining the change fits."},
 {t:"cr", line:"M: It’s not like Carla to miss a deadline.", o:["Maybe something came up. I’ll check on her.","Carla likes deadlines.","She missed the bus.","It’s like a deadline."], why:"He notes unusual behavior. Suggesting a reason and acting fits."},
 {t:"cr", line:"W: Wouldn’t it make more sense to hire a professional?", o:["Probably, but we don’t have the budget.","It makes a lot of noise.","I hired a car.","Yes, it wouldn’t."], why:"She suggests an alternative. Responding with a constraint fits."},
 {t:"cr", line:"M: I’m beginning to regret signing up for this course.", o:["Is the workload heavier than you expected?","I signed it too.","The course begins Monday.","I regret nothing."], why:"He expresses regret. Asking about the cause fits."},
 {t:"cr", line:"W: You could at least have warned me about the traffic.", o:["Sorry. I didn’t realize it was that bad.","The traffic is in the city.","I warned you about the rain.","At least it’s Friday."], why:"She complains. Apologizing fits."},
 {t:"cr", line:"M: There’s no way we’ll finish this by Friday.", o:["Then let’s ask for a short extension.","Friday is a nice day.","There is a way.","We finished it on Monday."], why:"He predicts failure. Suggesting a solution fits."},
 {t:"cr", line:"W: I was wondering if you’d had a chance to look at my proposal.", o:["I read it last night. I have a few suggestions.","I was wondering too.","The proposal is in English.","I had a chance yesterday to eat."], why:"A polite inquiry. Answering with status fits."},
 {t:"cr", line:"M: Hadn’t the museum already closed by the time you got there?", o:["Luckily, it was open late on Thursdays.","It closed my eyes.","I got there by bus.","The museum is old."], why:"He assumes a problem. Explaining why there was none fits."},
 {t:"conv", setting:"Listen to a conversation between a student and a professor.", lines:[
  "M: Professor Camacho, I’m considering a research topic for my final paper: the impact of social media on political participation.",
  "W: That’s an interesting area, but it’s very broad. Which country? Which platform? What kind of participation?",
  "M: I was thinking of young voters in Bolivia.",
  "W: Better. But even then, you’d need survey data, and collecting it properly takes months. You have six weeks.",
  "M: So should I choose something else?",
  "W: Not necessarily. You could analyze existing data. The national election study from 2020 includes questions on social media use. Start there, and narrow your question to what that data can actually answer."], qs:[
  {q:"What is the professor’s main concern about the student’s topic?", o:["It is too broad for the available time.","It is not related to the course.","Social media is not a serious subject.","Someone else is studying the same topic."], why:"It is “very broad,” and collecting survey data “takes months. You have six weeks.”"},
  {q:"What does the professor suggest?", o:["Using data that has already been collected","Changing to a completely different topic","Doing interviews with politicians","Collecting a large survey quickly"], why:"“You could analyze existing data … Start there.”"}
 ]},
 {t:"ann", setting:"Listen to an announcement at a university.", lines:[
  "M: Attention, students. Due to a scheduling conflict with the national holiday, the final exam for Introduction to Economics has been moved from Thursday, June 26, to Saturday, June 28, at nine a.m. in the main auditorium. Students who have a documented conflict with the new date, such as another exam or a work commitment, must notify the department office by Monday. Alternative arrangements will not be possible after that date."], qs:[
  {q:"Why has the exam been moved?", o:["The original date is a national holiday.","The auditorium is being repaired.","The professor is traveling.","Too many students failed the last exam."], why:"“Due to a scheduling conflict with the national holiday.”"},
  {q:"What can be inferred about a student who informs the office on Tuesday about a conflict?", o:["They will probably have to take the exam on Saturday.","They will automatically get a new date.","They will not have to take the exam.","They can take it on Thursday instead."], why:"“He or she must notify the office “by Monday. Alternative arrangements will not be possible after that date.”"}
 ]},
 {t:"talk", setting:"Listen to part of a talk in a sociology class.", lines:[
  "W: I want to discuss a concept called the “bystander effect.” In the 1960s, after a crime in New York in which, according to newspapers, many neighbors heard a woman calling for help and did nothing, two psychologists, John Darley and Bibb Latané, began a series of experiments.",
  "W: In one study, participants heard over an intercom that another participant was having a seizure. When they believed they were the only person who could hear it, most went to help quickly. When they thought four other people were also listening, far fewer helped, and those who did took much longer. Darley and Latané called this a diffusion of responsibility: the more people present, the less responsible each person feels.",
  "W: Now, later investigations showed that the original newspaper story was exaggerated. Fewer neighbors witnessed the event, and at least one did call the police. And a large study in 2019, using real security camera footage from three countries, found that in most conflicts, at least one bystander intervened. So the effect is real in experiments, but in real emergencies, people may be more helpful than the famous story suggested."], qs:[
  {q:"What is the talk mainly about?", o:["Research on whether people help others in groups","How to call the police in an emergency","Why crime increased in New York","How security cameras are used"], why:"The professor explains the bystander effect and later research on it."},
  {q:"What did Darley and Latané’s intercom study find?", o:["People helped less when they thought others could also help.","People always helped immediately.","Groups helped faster than individuals.","Most people did not hear the emergency."], why:"With four others listening, “far fewer helped.”"},
  {q:"Why does the professor mention the 2019 study?", o:["To show that people in real situations often do help","To support the original newspaper story","To explain how seizures are treated","To show that cameras reduce crime"], why:"It “found that in most conflicts, at least one bystander intervened.”"},
  {q:"What is the professor’s overall view of the bystander effect?", o:["It exists, but the popular story overstated it.","It was completely invented by newspapers.","It is stronger in real life than in experiments.","It only occurs in large cities."], why:"“The effect is real in experiments, but in real emergencies, people may be more helpful than the famous story suggested.”"}
 ]}
],
down:[
 {t:"cr", line:"W: Good evening. Are you ready to order?", o:["Yes, I’ll have the chicken, please.","Good morning.","I’m ready for school.","It’s eight o’clock."], why:"A waiter’s question. Ordering fits."},
 {t:"cr", line:"M: What’s your phone number?", o:["It’s 7-6-5-4-3-2-1.","It’s a new phone.","I have a phone.","At home."], why:"A question asking for a number."},
 {t:"cr", line:"W: Where do you study?", o:["At the public university.","Every night.","Math.","With friends."], why:"“Where” asks for a place."},
 {t:"cr", line:"M: Is it cold outside?", o:["Yes, take a jacket.","It’s Monday.","I’m outside.","At night."], why:"A yes/no question about weather."},
 {t:"cr", line:"W: How long is the film?", o:["About two hours.","It’s funny.","At the cinema.","On Saturday."], why:"“How long” asks about duration."},
 {t:"cr", line:"M: Can you speak more slowly, please?", o:["Of course, sorry.","I speak English.","It’s slow.","Please sit down."], why:"A request. Agreeing fits."},
 {t:"cr", line:"W: What did you do yesterday?", o:["I visited my grandmother.","I’m doing my homework.","Tomorrow.","It’s Thursday."], why:"A question about the past."},
 {t:"cr", line:"M: Do you like coffee or tea?", o:["I prefer tea.","Yes, I like.","It’s hot.","In the morning."], why:"A choice question."},
 {t:"conv", setting:"Listen to a conversation at a doctor’s office.", lines:[
  "W: Good morning. I have an appointment with Dr. Vargas at ten.",
  "M: What’s your name, please?",
  "W: Carmen López.",
  "M: Thank you, Ms. López. The doctor is a little late today. Please wait about fifteen minutes.",
  "W: No problem. Can I have a glass of water?",
  "M: Sure. The water is next to the window."], qs:[
  {q:"Why must the woman wait?", o:["The doctor is late.","She arrived early.","She has no appointment.","The office is closed."], why:"“The doctor is a little late today.”"},
  {q:"Where is the water?", o:["Next to the window","At the desk","In the doctor’s room","Outside"], why:"“The water is next to the window.”"}
 ]},
 {t:"ann", setting:"Listen to an announcement at a university.", lines:[
  "W: Good morning, students. The cafeteria will be closed today for repairs. You can buy sandwiches and drinks at the small shop next to the library. The cafeteria will open again tomorrow."], qs:[
  {q:"Why is the cafeteria closed?", o:["For repairs","Because it is a holiday","Because there is no food","Because of an exam"], why:"“Closed today for repairs.”"},
  {q:"Where can students buy sandwiches?", o:["At the shop next to the library","In the cafeteria","At the main gate","In the classroom"], why:"“At the small shop next to the library.”"}
 ]},
 {t:"talk", setting:"Listen to part of a talk in a biology class.", lines:[
  "M: Today we’re talking about butterflies. A butterfly’s life has four stages. First, it is an egg. Then a caterpillar comes out of the egg. The caterpillar eats leaves all day and grows very quickly.",
  "M: Next, the caterpillar makes a hard case around itself. This is called a chrysalis. Inside, its body changes completely. After a few weeks, a butterfly comes out. At first, its wings are wet and soft, so it waits for them to dry. Then it can fly away."], qs:[
  {q:"What is the talk mainly about?", o:["The life stages of a butterfly","How to catch butterflies","Why butterflies are colorful","What caterpillars eat"], why:"The professor describes the four stages of a butterfly’s life."},
  {q:"What does a caterpillar do most of the day?", o:["It eats leaves.","It sleeps.","It flies.","It makes eggs."], why:"“The caterpillar eats leaves all day.”"},
  {q:"What is a chrysalis?", o:["A hard case the caterpillar makes","A type of leaf","A baby butterfly","A butterfly’s egg"], why:"“The caterpillar makes a hard case around itself. This is called a chrysalis.”"},
  {q:"Why does a new butterfly wait before flying?", o:["Its wings need to dry.","It is hungry.","It is too cold.","It is looking for food."], why:"“Its wings are wet and soft, so it waits for them to dry.”"}
 ]}
]
},

writing:{
 bas:[
  {ctx:"Why do you look so happy?", parts:["=I","just","found","out","that","I","=passed the exam."]},
  {ctx:"How was your first day at the new job?", parts:["=It","was","much","less","stressful","than","=I expected."]},
  {ctx:"What did the doctor recommend?", parts:["=He","recommended","that","I","exercise","more","=often."]},
  {ctx:"Will you travel during the holidays?", parts:["=We","will","if","we","can","find","=cheap flights."]},
  {ctx:"Who designed this building?", parts:["=It","was","designed","by","a","young","=Bolivian architect."]},
  {ctx:"Have you ever tried rock climbing?", parts:["=I","tried","it","once,","but","I","=was too scared."]},
  {ctx:"Which bus should I take?", parts:["=The","one","that","stops","in","front","=of the hospital."]},
  {ctx:"Do you know how much the tickets cost?", parts:["=I’m","not","sure","how","much","they","=cost."], why:"Statement order: <i>how much they cost</i>."},
  {ctx:"Why is the office so quiet today?", parts:["=Most","of","the","team","is","working","=from home."]},
  {ctx:"What would you have done differently?", parts:["=I","would","have","started","studying","much","=earlier."], why:"Third conditional result: <i>would have started</i>."}
 ],
 email:{
  scenario:"<p>You recently bought a monthly pass for public transportation in your city. However, the card has stopped working, and the machines at the stations refuse it. You have already paid for the whole month, and now you have to buy single tickets.</p>",
  reader:"the customer service department of the transportation company",
  bullets:["Explain the problem with your card.","Describe how this situation is affecting you.","Say what you would like the company to do."],
  to:"atencion@transporteurbano.bo", subject:"Monthly pass not working",
  model:"<p>Dear Customer Service,</p><p>I am writing about a problem with my monthly transportation pass, card number 4471-2093. I bought the pass on May 1 at the Plaza Murillo station and paid 150 bolivianos for the whole month. Since May 9, however, the machines at every station reject the card and display the message “invalid card,” even though it is not damaged.</p><p>This is causing me real difficulties. I travel to work and back every day, so I have already spent about 60 bolivianos on single tickets in one week, in addition to the money I paid for the pass. I have also been late twice because of the long lines at the ticket windows.</p><p>Could you please replace my card as soon as possible and refund the cost of the single tickets? I have kept all the receipts and can send photos of them. I would also appreciate it if you could explain where I can collect the new card.</p><p>Thank you in advance for your help.</p><p>Sincerely,<br>Lucía Aramayo</p>"
 },
 disc:{
  course:"urban planning", prof:"Dr. Ríos",
  question:"<p>Many old buildings in city centers are in poor condition. Some people think governments should protect and restore them because they are part of the city’s history. Others think it is better to replace them with modern buildings that offer more housing and are safer. What should cities do with old buildings? Why?</p>",
  posts:[["Alejandra","Old buildings give a city its identity. If we replace them all with glass towers, every city will look the same. Restoring them also attracts tourists, which brings money to local businesses."],["Rodrigo","I understand, but many old buildings are dangerous and expensive to maintain. Cities need more housing, especially for young families. Modern buildings can house more people safely in the same space."]],
  model:"<p>In my opinion, cities should protect the most valuable old buildings but allow others to be replaced, which combines the strengths of both posts. Alejandra is right that historic buildings create a sense of identity. In my city, the restored colonial houses in the center are full of cafés, small museums and hostels, and they attract thousands of visitors every year. However, Rodrigo makes a good point about housing and safety. Not every old building has historical value; some are simply old. A good solution is for experts to create a list of buildings worth protecting, and give owners tax benefits to restore them. Other buildings could be replaced with modern housing, as long as the new designs respect the height and style of the street. This way, the city keeps its history while still meeting today’s needs.</p>"
 }
},

speaking:{
 lr:{setting:"You are starting a job at a city bookstore. Listen to the owner and repeat what she says.", items:[
  "Please put new books on the front table.",
  "Customers can order books that are not in stock.",
  "We offer a ten percent discount to teachers.",
  "Gift wrapping is free during the month of December.",
  "If a customer wants to return a book, ask for the receipt.",
  "The reading area at the back is for customers who want to look at books before buying.",
  "On the first Friday of every month, a local author comes to sign books, so the store stays open until nine."
 ]},
 iv:{topic:"A research study about friendship and social life", intro:"You have agreed to take part in a study about how people make and keep friends. A researcher will interview you online.", qs:[
  "Thank you for joining. To begin, how do you usually spend time with your friends?",
  "Some people have a large group of friends, while others prefer a few close friends. Which do you prefer, and why?",
  "Many people now keep in touch with friends mainly through social media and messaging apps. Do you think this makes friendships stronger or weaker? Why?",
  "Final question. Some people say it is harder to make new friends as an adult than as a child. Do you agree? Why or why not?"
 ], models:[
  "Usually we meet on weekends. We often go to a café or someone’s house to watch football or cook together. Once a month, we try to do something different, like a short hike outside the city. During the week, we mostly send messages because everyone is busy with work or university.",
  "I prefer a few close friends. With a big group, it’s fun, but the conversations are often superficial. With close friends, I can talk about serious problems and I know they’ll support me. For example, when I lost my job last year, two friends helped me prepare for interviews every weekend. That kind of support is very valuable.",
  "I think it depends on how you use them. Messaging apps help me keep in touch with friends who moved to other countries, which would be very difficult without technology. But if we only send emojis and never meet in person, the friendship becomes weaker. So, for me, apps are good to maintain friendships, but not to replace real meetings.",
  "I agree. As children, we see the same classmates every day, and we have lots of free time, so friendships happen naturally. As adults, we’re busy with work and family, and we don’t have as many opportunities to meet new people. That’s why I think joining clubs or classes is a good idea, because you meet people regularly with similar interests."
 ]}
}
};
