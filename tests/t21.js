/* StratSix Test Simulator · Test 21 · Writing module Mock 4. Original content. */
(window.BS_TESTS = window.BS_TESTS || {})[21] = {
n:21, title:"Mock test",

reading:{
m1:[
 {t:"cw", text:"Volcanic soil is among the most fertile on the planet. When a volcano erupts, it releases ash that contains minerals such as potassium and phosphorus. Over time, the ash breaks down and mixes with organic material, creating rich soil that is ideal for crops. This is why farming communities often live close to active volcanoes, despite the obvious dangers."},
 {t:"dl", doc:{kind:"notice", title:"University Gym · Towel Service", body:"<p>From March 1, the gym will <b>no longer provide free towels</b>. Members may bring their own towels or rent one at reception for Bs 3.</p><p>Members with a Premium membership will continue to receive towels free of charge. Rented towels must be returned to the basket by the exit.</p>"}, qs:[
  {q:"What is changing on March 1?", o:["Most members will have to pay for gym towels.","The gym will close at reception.","Premium memberships will cost more.","Members must wash their own towels at the gym."], why:"The gym “will no longer provide free towels,” except for Premium members."},
  {q:"Where should members leave rented towels?", o:["In the basket by the exit","At reception","In their locker","In the showers"], why:"“Rented towels must be returned to the basket by the exit.”"}
 ]},
 {t:"dl", doc:{kind:"email", from:"Hotel Mirador", to:"Sofía Herrera", subject:"Your booking: room upgrade", body:"<p>Dear Ms. Herrera,</p><p>Thank you for booking a standard room with us from <b>April 18 to April 21</b>. We are happy to inform you that, because your stay includes your birthday, we have upgraded you to a room with a view of the lake at no extra cost.</p><p>Breakfast is served from 7:00 to 10:00. Please note that check-in begins at 2:00 p.m.; if you arrive earlier, you can leave your luggage at reception.</p><p>We look forward to welcoming you.<br>Hotel Mirador</p>"}, qs:[
  {q:"Why did Ms. Herrera receive an upgrade?", o:["Her birthday falls during her stay.","She paid an extra fee.","The standard rooms were full.","She has stayed at the hotel before."], why:"“Because your stay includes your birthday, we have upgraded you.”"},
  {q:"What can Ms. Herrera do if she arrives at noon?", o:["Leave her bags at reception","Go directly to her room","Have breakfast","Change to another hotel"], why:"“If you arrive earlier, you can leave your luggage at reception.”"},
  {q:"What does the email say about the cost of the new room?", o:["It is the same as the original price.","It costs a little more.","It is free for one night only.","It includes free dinner."], why:"The upgrade is “at no extra cost.”"}
 ]},
 {t:"ap", doc:{kind:"passage", title:"How Penguins Stay Warm", body:"<p>Emperor penguins breed during the Antarctic winter, when temperatures can fall below minus forty degrees and winds blow at more than one hundred kilometers per hour. Surviving these conditions requires several clever adaptations.</p><p>First, penguins have a thick layer of fat under their skin and several layers of tightly packed feathers. The feathers overlap like roof tiles and trap a layer of warm air next to the body. Second, the blood vessels in their legs and feet are arranged so that warm blood flowing down to the feet passes cold blood returning to the body. Heat moves from one to the other, so the feet stay cold while the body keeps its warmth.</p><p>The most famous strategy, however, is huddling. Thousands of penguins stand close together in a large group, which greatly reduces the amount of body surface exposed to the wind. The temperature in the middle of a huddle can rise above twenty degrees. Interestingly, no penguin stays in the warm center for long. The group slowly moves, so that birds on the cold outside gradually take their turn in the middle.</p>"}, qs:[
  {q:"What is the passage mainly about?", o:["How emperor penguins survive extreme cold","Why penguins cannot fly","How penguins find food in winter","The weather in Antarctica"], why:"The passage describes several ways penguins keep warm."},
  {q:"According to paragraph 2, how do penguins’ feathers help them?", o:["They trap warm air near the body.","They help penguins swim faster.","They change color in winter.","They store fat."], why:"The feathers “trap a layer of warm air next to the body.”"},
  {q:"Why do penguins’ feet stay cold?", o:["Heat passes from warm blood to cold blood before reaching the feet.","Penguins stand on ice all day.","Their feet have no blood vessels.","They have no feathers on their feet."], why:"Warm blood going down passes cold blood coming back, and “heat moves from one to the other.”"},
  {q:"The word “gradually” in the passage is closest in meaning to", o:["little by little","quickly","rarely","together"], why:"Birds on the outside move to the center slowly."},
  {q:"What can be inferred about a penguin huddle?", o:["Every penguin gets some time in the warmer center.","Only the strongest penguins stay in the middle.","The penguins in the center are always the youngest.","The huddle does not move."], why:"“Birds on the cold outside gradually take their turn in the middle.”"}
 ]}
],
up:[
 {t:"cw", text:"The concept of opportunity cost lies at the heart of economic reasoning. Whenever a resource is used for one purpose, the benefit that could have been obtained from its best alternative use is necessarily sacrificed. A student who spends an evening at a part-time job, for instance, gives up not only leisure but potentially valuable study time, a cost that rarely appears in any financial calculation."},
 {t:"dl", doc:{kind:"schedule", title:"Weekend Cooking Classes · Mercado Rodríguez", body:"<table><thead><tr><th>Class</th><th>Day</th><th>Time</th><th>Price</th><th>Includes market tour</th></tr></thead><tbody><tr><td>Salteñas from scratch</td><td>Saturday</td><td>8:00–12:00</td><td>Bs 180</td><td>Yes</td></tr><tr><td>Andean soups</td><td>Saturday</td><td>15:00–18:00</td><td>Bs 140</td><td>No</td></tr><tr><td>Quinoa desserts</td><td>Sunday</td><td>10:00–13:00</td><td>Bs 120</td><td>Yes</td></tr></tbody></table><p>All classes are taught in Spanish with English support. Students who take two classes on the same weekend receive 20% off the second one.</p>"}, qs:[
  {q:"A visitor is free only on Saturday afternoon. Which class can she take?", o:["Andean soups","Salteñas from scratch","Quinoa desserts","None of them"], why:"Andean soups runs on Saturday from 15:00 to 18:00."},
  {q:"A student takes Salteñas from scratch and Quinoa desserts on the same weekend. What can be inferred?", o:["She will pay less than the full price for one of them.","She will not visit the market.","Both classes are on Saturday.","She will pay Bs 300 in total."], why:"Two classes on the same weekend give “20% off the second one,” so the total is less than Bs 300."}
 ]},
 {t:"dl", doc:{kind:"post", author:"Barrio Sopocachi Neighbors’ Group", meta:"Posted Saturday", body:"<p>Good news: after two years of meetings, the city has agreed to turn Calle Ecuador into a <b>pedestrian street on Sundays</b> from 8:00 a.m. to 2:00 p.m., starting next month.</p><p>Some shop owners were initially opposed, fearing fewer customers, but a trial in December showed sales actually increased by about 15%. Residents who need to move their cars on Sunday mornings should do so before 8:00. Emergency vehicles will still have access at all times.</p>"}, qs:[
  {q:"Why were some shop owners against the plan at first?", o:["They thought they would lose customers.","They wanted the street closed every day.","They did not want to work on Sundays.","They wanted more parking spaces."], why:"They were “fearing fewer customers.”"},
  {q:"What did the December trial show?", o:["Shops sold more when the street was closed to cars.","Most residents disliked the plan.","Emergency vehicles could not pass.","Fewer people visited the street."], why:"“Sales actually increased by about 15%.”"},
  {q:"The word “initially” in the post is closest in meaning to", o:["at first","strongly","secretly","later"], why:"They were opposed at the beginning."}
 ]},
 {t:"ap", doc:{kind:"passage", title:"The Myth of Multitasking", body:"<p>In an age of constant notifications, many people take pride in their ability to multitask: answering messages during meetings, listening to podcasts while writing reports, or checking social media while studying. Research in cognitive psychology, however, suggests that what most people call multitasking is something quite different. For tasks that require attention, the brain does not perform them simultaneously; instead, it switches rapidly between them.</p><p>Each switch carries a cost. When people move from one task to another, the brain must disengage from the first set of goals and rules and activate the second, a process that takes time even if it feels instantaneous. In laboratory experiments, participants who alternated between two simple tasks were consistently slower and made more errors than those who completed one task before starting the other. Some estimates suggest that frequent switching can reduce productivity by as much as forty percent.</p><p>Surprisingly, people who multitask most often do not appear to become better at it. A widely cited study at Stanford University found that heavy media multitaskers performed worse than light multitaskers on tests of filtering out irrelevant information. The researchers proposed that habitual multitasking may train the mind to be more easily distracted rather than more flexible. There are exceptions: highly practiced, automatic activities such as walking can be combined with conversation with little cost. But for work that demands concentration, the evidence strongly favors doing one thing at a time.</p>"}, qs:[
  {q:"According to paragraph 1, what does the brain actually do when people “multitask”?", o:["It switches quickly from one task to another.","It performs several tasks at exactly the same time.","It ignores one of the tasks completely.","It completes the easier task first."], why:"“The brain does not perform them simultaneously; instead, it switches rapidly between them.”"},
  {q:"Why does the author mention laboratory experiments with two simple tasks?", o:["To support the claim that switching has a cost","To show that multitasking improves speed","To describe how notifications work","To compare walking and talking"], why:"Participants who alternated “were consistently slower and made more errors.”"},
  {q:"The word “habitual” in the passage is closest in meaning to", o:["regular","rare","deliberate","difficult"], why:"Habitual multitasking is done regularly."},
  {q:"What did the Stanford study suggest about heavy multitaskers?", o:["They were worse at ignoring irrelevant information.","They were better at concentrating.","They learned to switch tasks faster.","They used less media than others."], why:"They “performed worse … on tests of filtering out irrelevant information.”"},
  {q:"Which of the following is presented as an exception?", o:["Walking while having a conversation","Writing a report while listening to a podcast","Studying while using social media","Answering messages during a meeting"], why:"“Highly practiced, automatic activities such as walking can be combined with conversation with little cost.”"}
 ]}
],
down:[
 {t:"cw", text:"The giant panda lives in the mountains of China. It has black and white fur and is very easy to recognize. Pandas eat almost only bamboo. Because bamboo has little energy, pandas spend about half of every day eating. An adult panda can eat more than twelve kilograms of bamboo in one day."},
 {t:"dl", doc:{kind:"notice", title:"Shop Hours This Week", body:"<p>Our shop will be closed on <b>Thursday</b> because of a national holiday.</p><p>On Friday, we will open as usual at 9:00 a.m.</p>"}, qs:[
  {q:"Why is the shop closed on Thursday?", o:["It is a holiday.","It is moving.","The owner is sick.","It is being painted."], why:"“Because of a national holiday.”"},
  {q:"When does the shop open on Friday?", o:["At 9:00 a.m.","At noon","At 10:00 a.m.","It is closed on Friday."], why:"“On Friday, we will open as usual at 9:00 a.m.”"}
 ]},
 {t:"dl", doc:{kind:"email", from:"Miguel", to:"Paula", subject:"Thank you!", body:"<p>Hi Paula,</p><p>Thank you for the birthday present! I love the book. I started reading it last night and I can’t stop.</p><p>Would you like to have lunch on Sunday? I want to take you to the new Peruvian restaurant near my house.</p><p>Miguel</p>"}, qs:[
  {q:"Why is Miguel writing?", o:["To thank Paula for a present","To ask for a book","To say he is sick","To invite Paula to his birthday"], why:"“Thank you for the birthday present!”"},
  {q:"What did Paula give Miguel?", o:["A book","A shirt","A cake","A ticket"], why:"“I love the book.”"},
  {q:"What does Miguel invite Paula to do?", o:["Have lunch","Watch a film","Read a book","Go shopping"], why:"“Would you like to have lunch on Sunday?”"}
 ]},
 {t:"ap", doc:{kind:"passage", title:"Sleep and Teenagers", body:"<p>Many teenagers find it hard to wake up early in the morning. Parents often think they are lazy, but scientists say there is another reason.</p><p>During the teenage years, the body clock changes. Teenagers start to feel sleepy later at night, often after eleven o’clock. But most schools start early, so many teenagers do not get enough sleep. Doctors say teenagers need about nine hours of sleep every night.</p><p>Some schools have tried starting classes later, at about nine o’clock. In these schools, students were less tired, and their grades improved. They also had fewer car accidents on the way to school. However, some parents say later classes are difficult because of their work schedules.</p>"}, qs:[
  {q:"What is the passage mainly about?", o:["Why teenagers have trouble waking up early","How to sleep well","Why parents work late","How schools teach science"], why:"The passage explains teenagers’ sleep and school start times."},
  {q:"According to the passage, why do teenagers feel sleepy later?", o:["Their body clock changes.","They are lazy.","They drink coffee.","They have too much homework."], why:"“During the teenage years, the body clock changes.”"},
  {q:"How much sleep do teenagers need?", o:["About nine hours","About six hours","About twelve hours","About seven hours"], why:"“Teenagers need about nine hours of sleep every night.”"},
  {q:"The word “improved” in the passage is closest in meaning to", o:["got better","got worse","stayed the same","were checked"], why:"Grades got better."},
  {q:"What problem do some parents mention?", o:["Later classes do not fit their work schedules.","Students sleep too much.","Schools close too early.","Students have more accidents."], why:"“Later classes are difficult because of their work schedules.”"}
 ]}
]
},

listening:{
m1:[
 {t:"cr", line:"W: Have you finished reading the report I sent you?", o:["Almost. I’ll send you my comments this afternoon.","The report is long.","I sent it yesterday.","Reading is fun."], why:"A yes/no question about a task. Giving the status fits."},
 {t:"cr", line:"M: Which floor is the human resources office on?", o:["The fourth, next to the elevators.","It opens at nine.","Ms. Paz works there.","It’s a small office."], why:"“Which floor” asks for a location."},
 {t:"cr", line:"W: I think I left my umbrella on the bus.", o:["You can call the bus company’s lost property office.","It’s raining a lot.","The bus was late.","My umbrella is blue."], why:"She reports a problem. Suggesting a solution fits."},
 {t:"cr", line:"M: How was your weekend in Cochabamba?", o:["Wonderful. The food was amazing.","By bus.","Next weekend.","With my sister."], why:"“How was” asks for an opinion."},
 {t:"cr", line:"W: Could you turn the music down a little?", o:["Sorry, of course.","It’s my favorite song.","The music is new.","I turned left."], why:"A request. Apologizing and agreeing fits."},
 {t:"cr", line:"M: Why did the store close so early today?", o:["It’s inventory day.","At five o’clock.","On the corner.","It sells clothes."], why:"“Why” asks for a reason."},
 {t:"cr", line:"W: I’ve been chosen to represent our school at the competition.", o:["That’s fantastic! You deserve it.","The school is big.","I chose a book.","The competition was hard."], why:"Good news. Congratulating fits."},
 {t:"cr", line:"M: Do you prefer working mornings or afternoons?", o:["Mornings. I have more energy early.","I work a lot.","It was this morning.","Yes, I do."], why:"A choice question. Choosing with a reason fits."},
 {t:"conv", setting:"Listen to a conversation between a student and an employee at the international office.", lines:[
  "W: Hi. I’m interested in the exchange program in Spain next year.",
  "M: Great. The application deadline is March 15. You’ll need a language certificate and two recommendation letters.",
  "W: I have a B2 certificate in Spanish. Is that enough?",
  "M: Actually, the program is taught in English, so you’ll need an English certificate. A B2 is the minimum.",
  "W: Oh. I haven’t taken an English exam yet.",
  "M: There’s a test date in February. If you register this week, you’ll get your results before the deadline."], qs:[
  {q:"What problem does the student discover?", o:["She needs a different language certificate.","The deadline has already passed.","The program is full.","She needs three recommendation letters."], why:"“The program is taught in English, so you’ll need an English certificate.”"},
  {q:"Why does the man suggest registering this week?", o:["So she can get her exam results in time","Because the exam is cheaper this week","Because the program starts in February","So she can practice Spanish"], why:"“If you register this week, you’ll get your results before the deadline.”"}
 ]},
 {t:"conv", setting:"Listen to a conversation between two friends.", lines:[
  "M: I’m thinking of adopting a cat. My apartment feels a bit empty.",
  "W: That’s a nice idea. But aren’t you traveling a lot for work these days?",
  "M: About one week a month. Is that a problem?",
  "W: Cats are fairly independent, but someone would still need to feed it and clean the litter box. Do you have a neighbor who could help?",
  "M: My sister lives in the same building. She loves animals.",
  "W: Then you should be fine. Just ask her before you adopt, not after."], qs:[
  {q:"What is the woman concerned about?", o:["Who will care for the cat while the man travels","The cost of adopting a cat","Whether cats are allowed in the building","The man’s allergy to cats"], why:"She asks about his travel and who would feed the cat."},
  {q:"What does the woman advise the man to do?", o:["Talk to his sister before adopting","Adopt two cats instead of one","Stop traveling for work","Buy an automatic feeder"], why:"“Just ask her before you adopt, not after.”"}
 ]},
 {t:"ann", setting:"Listen to an announcement at a university.", lines:[
  "M: Good morning, students. The university will hold its annual job fair next Wednesday in the main gymnasium from ten a.m. to four p.m. More than forty companies will attend, including several offering summer internships. Students are advised to bring printed copies of their CV and to dress professionally. Free workshops on interview skills will be held the day before in the library. Places are limited, so register online by Friday."], qs:[
  {q:"What is being announced?", o:["An event where students can meet employers","A new course on interview skills","The opening of a new gymnasium","A change in library hours"], why:"It announces the job fair with more than forty companies."},
  {q:"What should students do to attend the workshops?", o:["Register online by Friday","Bring their CV to the library","Go to the gymnasium on Wednesday","Ask a company for an invitation"], why:"“Places are limited, so register online by Friday.”"}
 ]},
 {t:"talk", setting:"Listen to part of a talk in a geography class.", lines:[
  "W: Today we’re looking at the Atacama Desert in northern Chile. It’s often called the driest non-polar place on Earth. Some weather stations there have never recorded rain. In some areas, the soil is so dry that NASA has used it to test equipment for missions to Mars.",
  "W: Why is it so dry? There are several reasons. To the east, the Andes mountains block moist air coming from the Amazon. To the west, a cold ocean current along the coast cools the air, and cool air doesn’t produce much rain. So the desert is trapped between two barriers.",
  "W: Yet the Atacama isn’t completely lifeless. Along the coast, there’s a thick fog called camanchaca. Some plants and insects survive by collecting water from it. Local communities have even built large nets that catch the fog and turn it into drinking water. And every few years, after rare rains, parts of the desert suddenly fill with flowers, an event people travel from all over to see."], qs:[
  {q:"What is the talk mainly about?", o:["Why a desert is so dry and how life survives there","How NASA plans missions to Mars","Why the Andes are so high","How to grow flowers in dry places"], why:"The professor explains the Atacama’s dryness and how life survives."},
  {q:"Why does the professor mention NASA?", o:["To show how extremely dry the soil is","To explain how rain is measured","To describe a new weather station","To compare Chile with the Amazon"], why:"The soil is so dry that NASA “has used it to test equipment for missions to Mars.”"},
  {q:"According to the professor, how does the ocean current affect the climate?", o:["It cools the air, which reduces rain.","It brings moist air from the Amazon.","It causes frequent storms.","It warms the coast."], why:"“A cold ocean current … cools the air, and cool air doesn’t produce much rain.”"},
  {q:"What do local communities do with the fog?", o:["Collect it as drinking water","Use it to grow flowers for tourists","Study it to predict rain","Avoid it because it is dangerous"], why:"They “built large nets that catch the fog and turn it into drinking water.”"}
 ]}
],
up:[
 {t:"cr", line:"W: I had no idea you spoke French.", o:["I lived in Montreal for three years.","I had an idea too.","French is a language.","I speak tomorrow."], why:"She expresses surprise. Explaining fits."},
 {t:"cr", line:"M: You’re not seriously thinking of quitting, are you?", o:["I am, actually. I’ve had a better offer.","I’m thinking about lunch.","I’m serious about coffee.","Quitting is a word."], why:"He is surprised. Confirming with a reason fits."},
 {t:"cr", line:"W: It might be worth calling ahead before we go.", o:["Good point. They might be fully booked.","I called yesterday.","It’s worth a lot.","Ahead of us is a car."], why:"She gives advice. Agreeing with a reason fits."},
 {t:"cr", line:"M: I wish I’d listened to your advice about the apartment.", o:["Is the noise really that bad?","I listened to music.","Your apartment is nice.","I wish you too."], why:"He expresses regret. Asking a related question fits."},
 {t:"cr", line:"W: Weren’t we supposed to hear back from the client by now?", o:["I’ll send them a reminder this afternoon.","We heard the music.","The client is from Lima.","Yes, we weren’t."], why:"She notes a delay. Offering to act fits."},
 {t:"cr", line:"M: Let’s not make a decision until we have all the facts.", o:["Agreed. I’ll ask finance for the numbers.","The facts are true.","We decided yesterday.","Let’s make lunch."], why:"He suggests waiting. Agreeing and acting fits."},
 {t:"cr", line:"W: The new intern seems a bit lost.", o:["I’ll show him around after lunch.","He lost his keys.","The intern is new.","I seem fine."], why:"She describes a situation. Offering help fits."},
 {t:"cr", line:"M: I take it you didn’t enjoy the film.", o:["Not really. The ending was disappointing.","I took it home.","The film was long.","I enjoy films."], why:"He makes an assumption. Confirming with a reason fits."},
 {t:"conv", setting:"Listen to a conversation between a student and a professor.", lines:[
  "W: Professor Lazo, I wanted to ask about the group project. One member of my group hasn’t done any work.",
  "M: I’m sorry to hear that. Have you talked to him directly?",
  "W: We sent messages, but he hasn’t answered for two weeks.",
  "M: OK. Here’s what I suggest. Divide the remaining tasks among the active members, and keep a record of who did what. At the end, each of you will submit a short evaluation of your teammates.",
  "W: So the grades won’t be the same for everyone?",
  "M: Not necessarily. The evaluations allow me to adjust individual grades. I’ll also contact him myself."], qs:[
  {q:"What problem does the student have?", o:["One group member is not contributing.","Her group has too many members.","The project deadline is too soon.","She disagrees with the topic."], why:"“One member of my group hasn’t done any work.”"},
  {q:"What does the professor imply about the final grades?", o:["Students may receive different grades based on their contributions.","Everyone in the group will receive the same grade.","The inactive student will automatically fail.","The project will not be graded."], why:"“The evaluations allow me to adjust individual grades.”"}
 ]},
 {t:"ann", setting:"Listen to an announcement at an airport.", lines:[
  "W: Attention, all passengers. Due to new security regulations, liquids in carry-on bags must now be in containers of one hundred milliliters or less, placed in a single transparent bag. Laptops and tablets must be removed from bags at the security checkpoint. Passengers traveling with medication or baby food are exempt from the liquid limit but must declare these items to security staff. To avoid delays, please prepare your items before reaching the checkpoint."], qs:[
  {q:"What is the main purpose of the announcement?", o:["To explain security rules for carry-on luggage","To announce a flight delay","To describe new duty-free products","To ask passengers to check in earlier"], why:"It explains liquid limits and electronics rules at security."},
  {q:"What can be inferred about a mother traveling with baby food?", o:["She may carry more than the usual liquid limit if she declares it.","She must leave the baby food at home.","She must put it in her checked luggage.","She will have to wait in a separate line."], why:"These items “are exempt from the liquid limit but must declare these items.”"}
 ]},
 {t:"talk", setting:"Listen to part of a talk in an environmental history class.", lines:[
  "M: I want to tell you about one of the great environmental success stories: the ozone layer. In the 1970s, scientists discovered that chemicals called CFCs, used in refrigerators and spray cans, were destroying ozone high in the atmosphere. Ozone protects us from ultraviolet radiation, which causes skin cancer and damages crops.",
  "M: At first, the chemical industry rejected the findings. Then, in 1985, British scientists found a huge hole in the ozone layer over Antarctica, much larger than anyone had predicted. That discovery changed public opinion quickly. Just two years later, in 1987, countries signed the Montreal Protocol, agreeing to phase out CFCs. Eventually, every country in the world signed it.",
  "M: Today, the ozone layer is slowly recovering, and it’s expected to return to its 1980 levels around the middle of this century. Now, why did this work when other environmental agreements have struggled? One reason is that substitutes for CFCs were available and relatively cheap, so changing didn’t require huge sacrifices. That’s an important lesson when we compare it with problems like climate change."], qs:[
  {q:"What is the talk mainly about?", o:["How the world successfully addressed damage to the ozone layer","How refrigerators work","Why skin cancer is increasing","How Antarctica was explored"], why:"The professor describes the ozone problem and the international response."},
  {q:"What effect did the discovery of the ozone hole have?", o:["It quickly changed public opinion.","It convinced scientists to stop studying CFCs.","It caused the chemical industry to increase production.","It was ignored for many years."], why:"“That discovery changed public opinion quickly.”"},
  {q:"According to the professor, why was the Montreal Protocol successful?", o:["Affordable alternatives to CFCs existed.","Only a few countries used CFCs.","The ozone hole closed on its own.","It required no changes from industry."], why:"“Substitutes for CFCs were available and relatively cheap.”"},
  {q:"Why does the professor mention climate change at the end?", o:["To suggest that it may be harder to solve because changes are more costly","To argue that it has already been solved","To show that CFCs cause climate change","To introduce a new agreement signed in 1987"], why:"The ozone lesson is that change was cheap, which he contrasts with problems like climate change."}
 ]}
],
down:[
 {t:"cr", line:"W: Hi, how are you?", o:["Good, thanks. And you?","I’m from Oruro.","At school.","It’s nine o’clock."], why:"A greeting."},
 {t:"cr", line:"M: Where do you live?", o:["Near the park.","With my parents.","Every day.","It’s big."], why:"“Where” asks for a place."},
 {t:"cr", line:"W: What time do you get up?", o:["At six thirty.","In my bedroom.","I like mornings.","Every day."], why:"“What time” asks for a time."},
 {t:"cr", line:"M: Do you have any brothers or sisters?", o:["Yes, one sister.","She is nice.","I have a car.","They live here."], why:"A yes/no question about family."},
 {t:"cr", line:"W: Can you open the window, please?", o:["Sure.","It’s a window.","I opened the door.","It’s hot outside."], why:"A request. Agreeing fits."},
 {t:"cr", line:"M: How much are these apples?", o:["Ten bolivianos a kilo.","They’re red.","From the farm.","Very sweet."], why:"“How much” asks for a price."},
 {t:"cr", line:"W: Whose phone is ringing?", o:["I think it’s mine.","It’s loud.","It’s new.","On the table."], why:"“Whose” asks for an owner."},
 {t:"cr", line:"M: See you tomorrow!", o:["See you!","I saw it.","Tomorrow is Friday.","Yes, I see."], why:"A goodbye. A matching goodbye fits."},
 {t:"conv", setting:"Listen to a conversation at a restaurant.", lines:[
  "M: Good evening. A table for two, please.",
  "W: Inside or outside?",
  "M: Inside, please. It’s a bit cold tonight.",
  "W: Of course. Here are the menus. Today’s special is grilled fish with rice.",
  "M: That sounds good. And can we have some water?",
  "W: Sure. I’ll bring it right away."], qs:[
  {q:"Why does the man want to sit inside?", o:["It is cold.","It is raining.","It is noisy outside.","Outside is full."], why:"“It’s a bit cold tonight.”"},
  {q:"What is today’s special?", o:["Grilled fish with rice","Chicken soup","Pasta","Steak"], why:"“Today’s special is grilled fish with rice.”"}
 ]},
 {t:"ann", setting:"Listen to an announcement in a store.", lines:[
  "M: Attention, shoppers. Our store will close in fifteen minutes. Please bring your items to the checkout. The store opens again tomorrow at eight. Thank you."], qs:[
  {q:"What will happen in fifteen minutes?", o:["The store will close.","The store will open.","A sale will start.","The checkout will move."], why:"“Our store will close in fifteen minutes.”"},
  {q:"When does the store open tomorrow?", o:["At eight","At nine","At ten","At noon"], why:"“The store opens again tomorrow at eight.”"}
 ]},
 {t:"talk", setting:"Listen to part of a talk in a history class.", lines:[
  "M: Today we’re talking about the Olympic Games. The first Olympic Games were in ancient Greece, almost three thousand years ago. They were held every four years in a place called Olympia.",
  "M: At first, there was only one race, a short running race. Later, there were more sports, like wrestling and horse racing. The winners did not get gold medals. They got a crown made of olive leaves. The modern Olympic Games started in 1896 in Athens. Today, athletes from more than two hundred countries take part."], qs:[
  {q:"What is the talk mainly about?", o:["The history of the Olympic Games","How to run fast","The history of Athens","Famous athletes"], why:"The professor describes the ancient and modern Olympics."},
  {q:"Where were the first Olympic Games?", o:["In Olympia, Greece","In Rome","In Paris","In Athens in 1896"], why:"“They were held every four years in a place called Olympia.”"},
  {q:"What did the first winners receive?", o:["A crown of olive leaves","A gold medal","Money","A horse"], why:"“They got a crown made of olive leaves.”"},
  {q:"When did the modern Olympic Games start?", o:["In 1896","Three thousand years ago","In 1996","In 1900"], why:"“The modern Olympic Games started in 1896 in Athens.”"}
 ]}
]
},

writing:{
 bas:[
  {ctx:"Why didn’t you buy the jacket?", parts:["=It","was","too","expensive","for","my","=budget."]},
  {ctx:"How was the conference?", parts:["=The","speakers","were","more","interesting","than","=last year."]},
  {ctx:"What did the mechanic tell you?", parts:["=He","said","the","car","would","be","=ready tomorrow."], why:"Reported speech: <i>will</i> becomes <i>would</i>."},
  {ctx:"Are you joining us for dinner?", parts:["=I","will","if","I","can","leave","=the office early."]},
  {ctx:"Why is the road so dark?", parts:["=The","street","lights","haven’t","been","fixed","=yet."], why:"Present perfect passive: <i>haven’t been fixed</i>."},
  {ctx:"How long have you studied English?", parts:["=I","have","been","learning","it","since","=I was ten."]},
  {ctx:"What kind of job are you looking for?", parts:["=I","want","a","job","that","lets","=me travel."], why:"<i>that lets me travel</i> describes <i>a job</i>."},
  {ctx:"Do you know what time the film starts?", parts:["=I","think","it","starts","at","half","=past eight."]},
  {ctx:"Why are you moving to Santa Cruz?", parts:["=My","company","has","offered","me","a","=better position there."]},
  {ctx:"Would you like to come hiking with us?", parts:["=I","would","love","to,","but","I","=have an exam on Monday."]}
 ],
 email:{
  scenario:"<p>You are taking an evening English course at a language institute. The classroom you use is very hot, the projector often stops working, and there are not enough chairs for all students. Your classmates have asked you to write to the academic coordinator.</p>",
  reader:"the academic coordinator, Mrs. Valdivia",
  bullets:["Describe the problems with the classroom.","Explain how the problems affect students’ learning.","Suggest possible solutions."],
  to:"coordinacion@institutoidiomas.edu.bo", subject:"Problems in Room 7 (Tuesday/Thursday evening class)",
  model:"<p>Dear Mrs. Valdivia,</p><p>I am writing on behalf of the students in the Tuesday and Thursday evening B1 class in Room 7. We enjoy the course very much, but there are some problems with the classroom that we would like to bring to your attention.</p><p>First, the room is extremely hot, because the windows do not open and there is no fan. Second, the projector stops working several times during each class. Finally, there are only eighteen chairs for twenty-two students, so the last students to arrive have to bring chairs from other rooms.</p><p>These problems make it difficult to concentrate. Our teacher often loses ten or fifteen minutes restarting the projector, and in the heat many students feel tired and stop participating by the end of the lesson.</p><p>Would it be possible to move our class to a larger room, or at least to repair the projector and add a fan and four chairs? We would be very grateful for any improvement.</p><p>Kind regards,<br>Andrea Mercado, on behalf of the B1 evening class</p>"
 },
 disc:{
  course:"political science", prof:"Dr. Arnez",
  question:"<p>In some countries, voting in national elections is compulsory, and citizens who do not vote must pay a small fine. Supporters say this makes elections more representative. Opponents say people should be free to choose whether to vote. Should voting be compulsory? Why or why not?</p>",
  posts:[["Daniela","I believe voting should be compulsory. When voting is voluntary, mostly older and wealthier people vote, so politicians ignore young and poor citizens. If everyone has to vote, the government has to listen to all groups."],["Ignacio","I disagree. Forcing people to vote doesn’t make them informed. People who are not interested might just choose randomly. Also, the freedom to not vote is a way to show you don’t support any of the options."]],
  model:"<p>I agree with Daniela that compulsory voting makes elections more representative, although Ignacio’s concern about uninformed voters deserves an answer. In countries where voting is voluntary, politicians focus their promises on the groups that actually vote, and young people are often left out. When everyone must vote, parties have to design policies for the whole population. Bolivia is a good example: voting is compulsory, and participation is usually above eighty percent, which gives the results strong legitimacy. Regarding Ignacio’s point, compulsory voting does not have to remove the freedom to protest, because citizens can still cast a blank vote. As for uninformed voters, I think the obligation to vote actually encourages people to pay more attention to politics, since they know they will have to make a choice.</p>"
 }
},

speaking:{
 lr:{setting:"You are starting a job at a hotel reception. Listen to the manager and repeat what she says.", items:[
  "Please greet every guest with a smile.",
  "Check-in starts at two in the afternoon.",
  "Breakfast is served in the dining room until ten.",
  "Guests can leave their luggage here after they check out.",
  "If a guest complains about a room, call the manager on duty.",
  "Remind guests that the swimming pool is closed on Monday mornings for cleaning.",
  "When tour groups arrive, prepare their room keys in advance, because they usually come all at the same time."
 ]},
 iv:{topic:"A research study about health and lifestyle", intro:"You have agreed to take part in a study about everyday health habits. A researcher will interview you online.", qs:[
  "Thank you for joining. To begin, what do you do to stay healthy in your daily life?",
  "Some people prefer to exercise alone, while others prefer team sports or group classes. Which do you prefer, and why?",
  "Many people today spend most of their day sitting, at work or at school. What do you think companies and schools could do to reduce this problem?",
  "Final question. Some people think the government should be responsible for people’s health, for example by taxing unhealthy food. Others think health is a personal responsibility. What is your opinion?"
 ], models:[
  "I try to keep a simple routine. I walk to work when the weather is good, which takes about thirty minutes, and I go to the gym twice a week. I also try to cook at home most days instead of eating fast food. The hardest part for me is sleep, because I often stay up late, but I’m trying to go to bed before midnight.",
  "I prefer group classes. When I exercise alone, I often find excuses not to go, but if I’ve booked a class, I feel I have to attend. Also, the instructor corrects my technique, and it’s more fun with other people. For example, I started a dance class last year, and now I look forward to it every week.",
  "Companies and schools could make small changes that have a big effect. For example, they could offer standing desks or encourage short movement breaks every hour. Schools could include more active lessons, like classes outdoors. In my office, we started having walking meetings for small topics, and everyone feels more energetic afterwards.",
  "I think it’s a shared responsibility. People should make their own choices, but the government can make healthy choices easier. For example, if healthy food is expensive and junk food is cheap, it’s difficult for families with less money to eat well. So I support taxes on very unhealthy products if the money is used to make fruit and vegetables cheaper."
 ]}
}
};
