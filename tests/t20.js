/* StratSix Test Simulator · Test 20 · Writing module Mock 3. Original content. */
(window.BS_TESTS = window.BS_TESTS || {})[20] = {
n:20, title:"Mock test",

reading:{
m1:[
 {t:"cw", text:"Hedgehogs are small mammals covered in thousands of sharp spines. When they feel threatened, they roll into a tight ball so that only the spines are exposed, which protects their soft belly from predators. Hedgehogs are active mainly at night, when they search gardens and hedges for insects, worms and snails. In cold countries, they spend the winter in a deep sleep."},
 {t:"dl", doc:{kind:"notice", title:"Coworking Space · Meeting Rooms", body:"<p>Members can book the meeting rooms for up to <b>two hours per day</b> free of charge. Additional time costs Bs 30 per hour.</p><p>Bookings must be made through the app. If you do not arrive within 15 minutes of your booking, the room will be released for other members.</p>"}, qs:[
  {q:"How much does a member pay for a three-hour meeting?", o:["Bs 30","Nothing","Bs 60","Bs 90"], why:"Two hours are free, and the extra hour costs Bs 30."},
  {q:"What happens if a member is 20 minutes late for a booking?", o:["Other members may take the room.","The member pays a fine.","The booking is moved to the next day.","The member must book through reception."], why:"“If you do not arrive within 15 minutes … the room will be released.”"}
 ]},
 {t:"dl", doc:{kind:"email", from:"Carolina Suárez", to:"Neighbors of Edificio Los Pinos", subject:"Noise from renovation work", body:"<p>Dear neighbors,</p><p>I am writing to let you know that we will be renovating our kitchen in apartment 5B from <b>June 3 to June 14</b>. The builders will work from 9:00 a.m. to 5:00 p.m. on weekdays only, and the noisiest work will happen during the first three days.</p><p>We are sorry for any inconvenience. If the noise causes you a serious problem, for example if you work from home or have a small baby, please call me and we will try to schedule the loudest tasks at a better time.</p><p>Carolina (5B)</p>"}, qs:[
  {q:"Why is Carolina writing to her neighbors?", o:["To warn them about noise from building work","To complain about noise from another apartment","To invite them to see her new kitchen","To ask for help with the renovation"], why:"She is “renovating our kitchen” and wants to let neighbors know."},
  {q:"When will the work be loudest?", o:["At the beginning of the renovation","On weekends","In the evenings","On the last day"], why:"“The noisiest work will happen during the first three days.”"},
  {q:"What does Carolina offer to do?", o:["Change the time of noisy work for neighbors with special needs","Pay for neighbors to stay in a hotel","Stop the work if anyone complains","Finish the work in one week"], why:"“We will try to schedule the loudest tasks at a better time.”"}
 ]},
 {t:"ap", doc:{kind:"passage", title:"The Accidental Invention of the Microwave Oven", body:"<p>Many important inventions began as accidents, and the microwave oven is one of the best-known examples. In 1945, an American engineer named Percy Spencer was working on radar equipment, which uses short radio waves called microwaves to detect aircraft. One day, while standing near an active machine, he noticed that a chocolate bar in his pocket had melted.</p><p>Spencer was curious rather than alarmed. He placed some corn kernels near the machine, and they popped. He then tried an egg, which cooked so quickly that it exploded. He realized that microwaves could heat food by making the water molecules inside it vibrate rapidly, which produces heat from within.</p><p>His company soon built the first microwave oven, but it was nearly two meters tall, weighed over 300 kilograms and cost as much as a car, so it was used only in restaurants and ships. It took more than twenty years of improvements before smaller, cheaper models appeared in homes. Today, microwave ovens are found in most kitchens around the world, although many cooks still prefer traditional ovens for baking, because microwaves do not make food crispy or brown.</p>"}, qs:[
  {q:"What is the passage mainly about?", o:["How the microwave oven was invented and developed","How radar detects aircraft","Why chocolate melts easily","How to bake food in a microwave"], why:"The passage describes Spencer’s discovery and the development of the oven."},
  {q:"What made Spencer notice the effect of microwaves?", o:["A chocolate bar in his pocket melted.","His radar machine broke.","An egg exploded in a restaurant.","He burned his hand."], why:"“He noticed that a chocolate bar in his pocket had melted.”"},
  {q:"According to the passage, how do microwaves heat food?", o:["They make water molecules in the food vibrate.","They burn the outside of the food.","They add hot air to the food.","They remove water from the food."], why:"Microwaves make “the water molecules inside it vibrate rapidly.”"},
  {q:"The word “alarmed” in the passage is closest in meaning to", o:["worried","excited","confused","injured"], why:"He was curious, not worried."},
  {q:"Why were the first microwave ovens not used in homes?", o:["They were too large and expensive.","They did not cook food well.","People thought they were dangerous.","They used too much water."], why:"It was nearly two meters tall, very heavy and “cost as much as a car.”"}
 ]}
],
up:[
 {t:"cw", text:"Urban heat islands are areas within cities that are significantly warmer than the surrounding countryside. Dark surfaces such as asphalt absorb sunlight during the day and release the stored heat slowly at night, while the scarcity of vegetation reduces natural cooling. Planners increasingly recommend reflective roofs and additional trees as relatively inexpensive measures to reduce these temperature differences."},
 {t:"dl", doc:{kind:"schedule", title:"Spanish for Visitors · Course Options", body:"<table><thead><tr><th>Course</th><th>Hours per week</th><th>Length</th><th>Price</th><th>Level</th></tr></thead><tbody><tr><td>Survival Spanish</td><td>6</td><td>2 weeks</td><td>$120</td><td>Beginner only</td></tr><tr><td>Intensive</td><td>20</td><td>1–8 weeks</td><td>$190 per week</td><td>All levels</td></tr><tr><td>Conversation Club</td><td>4</td><td>Ongoing</td><td>$15 per session</td><td>Intermediate and above</td></tr></tbody></table><p>A free level test is required for all courses except Survival Spanish. Students who book four or more weeks of Intensive receive one free week of Conversation Club.</p>"}, qs:[
  {q:"An intermediate student has three weeks and wants as many class hours as possible. Which course is best?", o:["Intensive","Survival Spanish","Conversation Club","She cannot take any course."], why:"Intensive gives 20 hours a week and accepts all levels; Survival Spanish is for beginners only."},
  {q:"What can be inferred about a student who books five weeks of Intensive?", o:["She will receive some Conversation Club sessions at no cost.","She does not need a level test.","She will pay $190 in total.","She must be a beginner."], why:"Four or more weeks of Intensive includes “one free week of Conversation Club.”"}
 ]},
 {t:"dl", doc:{kind:"post", author:"Biblioteca Municipal", meta:"Posted Wednesday", body:"<p>We are pleased to announce that late fees for children’s books have been <b>permanently eliminated</b>. Research shows that fines discourage families from using the library, and many children stopped borrowing books because of small debts.</p><p>Books must still be returned, of course. If a book is more than two months late, the borrower’s card will be temporarily blocked until the book is returned or replaced. Fines for adult books remain unchanged.</p>"}, qs:[
  {q:"Why did the library stop charging late fees for children’s books?", o:["Fines were preventing some families from using the library.","The library needed more space for books.","Children always returned books on time.","Parents complained about the price of books."], why:"“Fines discourage families from using the library.”"},
  {q:"What happens if a child’s book is very late?", o:["The card cannot be used until the book comes back.","The family must pay a large fine.","The child loses library membership permanently.","Nothing happens."], why:"The card “will be temporarily blocked until the book is returned or replaced.”"},
  {q:"The word “permanently” in the post is closest in meaning to", o:["for all time","for a short period","partly","for children only"], why:"The change will not end."}
 ]},
 {t:"ap", doc:{kind:"passage", title:"Why Bilingual Brains May Age More Slowly", body:"<p>For much of the twentieth century, raising children with two languages was widely discouraged. Educators feared that bilingual children would become confused, learn both languages poorly and fall behind at school. Early studies appeared to confirm these fears, but most of them compared bilingual children from poor immigrant families with monolingual children from wealthier backgrounds, so the differences they found probably had more to do with economic circumstances than with language.</p><p>Later research, which controlled for such factors, painted a very different picture. Some studies found that bilingual children performed better on tasks requiring them to ignore irrelevant information and switch between rules. One explanation is that bilinguals constantly practice controlling two languages that are active in the mind at the same time; every time they speak, they must suppress the language they are not using. This practice, researchers suggested, might strengthen the brain’s general control systems.</p><p>The most striking claims concern old age. Several studies in Canada and India reported that bilingual patients developed the symptoms of dementia, on average, four to five years later than monolingual patients with similar levels of brain damage. Bilingualism does not seem to prevent the underlying disease, but it may help the brain compensate for damage for longer. It should be noted, however, that the evidence is mixed: some large studies have found no advantage, and researchers continue to debate how strong and consistent the effects really are.</p>"}, qs:[
  {q:"According to paragraph 1, why were early studies of bilingual children unreliable?", o:["They did not account for differences in family income.","They studied too few children.","They tested children only in one language.","They were carried out by teachers."], why:"The differences “probably had more to do with economic circumstances than with language.”"},
  {q:"According to paragraph 2, why might bilingualism strengthen the brain’s control systems?", o:["Bilinguals must constantly suppress the language they are not using.","Bilinguals learn grammar rules more quickly.","Bilinguals read more books than monolinguals.","Bilinguals use different parts of the brain for each language."], why:"“Every time they speak, they must suppress the language they are not using.”"},
  {q:"The word “compensate” in the passage is closest in meaning to", o:["make up for a loss","recover completely","become aware","give up"], why:"The brain may make up for the damage for longer."},
  {q:"What can be inferred about bilingual patients with dementia?", o:["They may have brain damage but show symptoms later.","They never develop dementia.","They have less brain damage than monolinguals.","They forget their second language first."], why:"Bilingualism “does not seem to prevent the underlying disease, but it may help the brain compensate.”"},
  {q:"Why does the author mention that “the evidence is mixed”?", o:["To show that the benefits of bilingualism are not fully proven","To argue that bilingualism is harmful","To explain why early studies were correct","To suggest that dementia cannot be studied"], why:"“Some large studies have found no advantage, and researchers continue to debate.”"}
 ]}
],
down:[
 {t:"cw", text:"Strawberries are a popular fruit in many countries. They are red, sweet and soft. Strawberries grow on small plants close to the ground. Unlike most fruits, they have their seeds on the outside. One strawberry can have about two hundred seeds. Strawberries are healthy because they contain a lot of vitamin C."},
 {t:"dl", doc:{kind:"notice", title:"Office Kitchen", body:"<p>Please wash your cups after you use them.</p><p>The coffee machine is cleaned every <b>Monday morning</b>. Please do not use it before 10:00 a.m. on Mondays.</p>"}, qs:[
  {q:"What should people do after using their cups?", o:["Wash them","Leave them in the sink","Take them home","Put them in the machine"], why:"“Please wash your cups after you use them.”"},
  {q:"When can people NOT use the coffee machine?", o:["On Monday before 10:00 a.m.","Every afternoon","On Fridays","After lunch"], why:"“Please do not use it before 10:00 a.m. on Mondays.”"}
 ]},
 {t:"dl", doc:{kind:"email", from:"Escuela Primaria San Martín", to:"Parents", subject:"Sports Day", body:"<p>Dear parents,</p><p>Our school Sports Day is on <b>Friday, September 20</b>. Children should wear their sports clothes and bring a hat and water.</p><p>Parents are welcome to watch. The games start at 9:00 a.m. and finish at 1:00 p.m. There will be no classes that day.</p><p>Thank you,<br>The School Office</p>"}, qs:[
  {q:"What is the email about?", o:["A sports event at school","A school trip","A parents’ meeting","A new teacher"], why:"It is about “our school Sports Day.”"},
  {q:"What should children bring?", o:["A hat and water","Lunch and books","Money","A ball"], why:"“Bring a hat and water.”"},
  {q:"What can parents do?", o:["Watch the games","Play in the games","Teach a class","Bring food for everyone"], why:"“Parents are welcome to watch.”"}
 ]},
 {t:"ap", doc:{kind:"passage", title:"The Story of Jeans", body:"<p>Today, people all over the world wear jeans. But jeans were first made as work clothes. In the 1870s, a tailor called Jacob Davis made strong trousers for workers in the United States. The workers needed clothes that did not break easily.</p><p>Davis had a good idea. He put small metal pieces called rivets on the pockets, because pockets often tore. He worked with Levi Strauss, a man who sold strong cloth called denim. Together, they made the first blue jeans in 1873.</p><p>For many years, only workers wore jeans. Then, in the 1950s, young people saw actors wearing jeans in films, and jeans became fashionable. Now, people wear them to school, to work and to parties.</p>"}, qs:[
  {q:"What is the passage mainly about?", o:["The history of jeans","How to wash jeans","Famous actors","How cloth is made"], why:"The passage tells how jeans started and became popular."},
  {q:"Who were the first jeans made for?", o:["Workers","Actors","Students","Children"], why:"“Jeans were first made as work clothes.”"},
  {q:"Why did Davis put rivets on the pockets?", o:["Pockets often tore.","They looked nice.","Workers asked for colors.","They made jeans cheaper."], why:"“Because pockets often tore.”"},
  {q:"The word “fashionable” in the passage is closest in meaning to", o:["popular and stylish","expensive","strong","old"], why:"Jeans became popular with young people."},
  {q:"Why did young people start wearing jeans in the 1950s?", o:["They saw actors wearing them in films.","Jeans became cheaper.","Schools required them.","Workers gave them away."], why:"“Young people saw actors wearing jeans in films.”"}
 ]}
]
},

listening:{
m1:[
 {t:"cr", line:"M: Do you know if the bank is open on Saturdays?", o:["Only in the morning, I think.","It’s a big bank.","I went to the bank.","I opened an account."], why:"A question about opening days. Giving the hours fits."},
 {t:"cr", line:"W: What did you think of the lecture?", o:["It was interesting, but a bit too long.","In room 204.","At ten o’clock.","Professor Díaz gave it."], why:"“What did you think” asks for an opinion."},
 {t:"cr", line:"M: My laptop just stopped working.", o:["Have you tried restarting it?","My laptop is new.","It works on Mondays.","I stopped at the store."], why:"He reports a problem. Suggesting a solution fits."},
 {t:"cr", line:"W: Where did you get those beautiful flowers?", o:["From the market near my house.","They’re for my mother.","Yesterday afternoon.","They’re roses."], why:"“Where” asks for a place."},
 {t:"cr", line:"M: Can we change the meeting to Thursday?", o:["Thursday works for me.","The meeting was good.","I changed my shirt.","It’s Tuesday today."], why:"A request. Agreeing fits."},
 {t:"cr", line:"W: How long will the repairs take?", o:["About two weeks.","They’re expensive.","On the roof.","A local company."], why:"“How long” asks about duration."},
 {t:"cr", line:"M: I passed my driving test!", o:["Congratulations! That’s great news.","I drive a car.","The test was yesterday.","I passed the salt."], why:"Good news. Congratulating fits."},
 {t:"cr", line:"W: Would you rather walk or take a taxi?", o:["Let’s walk. It’s a nice evening.","I took a taxi.","Walking is healthy for you.","Yes, I would."], why:"A choice question. Choosing with a reason fits."},
 {t:"conv", setting:"Listen to a conversation between a student and an employee at the university bookstore.", lines:[
  "W: Hi. I bought this textbook last week, but my professor just told us we need the newer edition.",
  "M: I see. Do you have the receipt?",
  "W: Yes, here it is.",
  "M: OK. Since it’s within fourteen days and the book is in good condition, I can exchange it. The new edition costs thirty bolivianos more, though.",
  "W: That’s fine. Is there a used copy, by any chance?",
  "M: Not of the new edition, sorry. It just came out this semester."], qs:[
  {q:"Why does the student want to exchange the book?", o:["She bought the wrong edition.","The book is damaged.","She dropped the course.","She found it cheaper online."], why:"Her professor said “we need the newer edition.”"},
  {q:"Why is no used copy available?", o:["The new edition is very recent.","Students keep their books.","The bookstore doesn’t sell used books.","All the used copies were sold this morning."], why:"“It just came out this semester.”"}
 ]},
 {t:"conv", setting:"Listen to a conversation between two coworkers.", lines:[
  "M: Are you going to the training session on the new software tomorrow?",
  "W: I signed up, but I’m not sure I need it. I’ve used similar programs before.",
  "M: I heard it’s quite different. The way you create reports has completely changed.",
  "W: Really? Reports are most of what I do.",
  "M: Then I’d definitely go. Also, after next week, the old system will be switched off.",
  "W: In that case, I’d better not miss it."], qs:[
  {q:"Why is the woman unsure about going to the training?", o:["She thinks she already knows similar software.","She has another meeting.","She doesn’t create reports.","The session is too long."], why:"“I’ve used similar programs before.”"},
  {q:"What finally convinces the woman to attend?", o:["Learning that the old system will soon stop working","Learning that the training is free","Learning that her manager will be there","Learning that the session is online"], why:"After hearing the old system “will be switched off,” she decides not to miss it."}
 ]},
 {t:"ann", setting:"Listen to an announcement at a sports center.", lines:[
  "W: Attention, members. The indoor pool will be closed from Monday to Wednesday next week for its annual cleaning. During this time, members may use the outdoor pool, which will extend its hours until eight p.m. Swimming lessons scheduled for these days will be moved to the following week. Please check the new times on the board at the entrance."], qs:[
  {q:"What will happen to the outdoor pool next week?", o:["It will stay open later.","It will close for cleaning.","It will be used only for lessons.","It will open only on weekends."], why:"It “will extend its hours until eight p.m.”"},
  {q:"Where can members find the new lesson times?", o:["On the board at the entrance","On the website","From their instructor","In an email"], why:"“Please check the new times on the board at the entrance.”"}
 ]},
 {t:"talk", setting:"Listen to part of a talk in an anthropology class.", lines:[
  "M: Today let’s look at a question that sounds simple: why do humans cook? Every human society cooks food, and no other animal does. One researcher, Richard Wrangham, has argued that cooking didn’t just change what we eat; it changed our bodies.",
  "M: His reasoning goes like this. Cooked food is softer and easier to digest, so our bodies get more energy from it while spending less energy chewing and digesting. Compared with other primates, humans have small teeth, small jaws and a relatively short gut. Wrangham thinks these features evolved because our ancestors were already eating cooked food.",
  "M: And here’s the most interesting part. Our brains use about twenty percent of our energy, which is a lot. Wrangham suggests that the extra energy from cooking is what allowed our ancestors’ brains to grow larger. Now, not everyone agrees. The main problem is timing: clear evidence of controlled fire is younger than he would expect. But the idea has made many researchers take cooking much more seriously."], qs:[
  {q:"What is the talk mainly about?", o:["A theory that cooking changed human evolution","How to cook food safely","Why other primates do not use fire","How the human brain uses energy"], why:"The professor explains Wrangham’s theory about cooking and human bodies."},
  {q:"According to the theory, why do humans have small teeth and jaws?", o:["Our ancestors ate softer, cooked food.","Humans eat less meat than other primates.","Our brains are too large.","Humans chew food more slowly."], why:"These features “evolved because our ancestors were already eating cooked food.”"},
  {q:"Why does the professor mention that the brain uses twenty percent of our energy?", o:["To explain why extra energy from cooking may have mattered","To show that humans need to eat more meat","To argue that the brain is inefficient","To compare humans with modern animals"], why:"The extra energy “allowed our ancestors’ brains to grow larger.”"},
  {q:"What is the main criticism of the theory?", o:["The evidence of early fire use does not match the timing.","Cooked food has less energy.","Other animals also cook.","Primates have short guts too."], why:"“Clear evidence of controlled fire is younger than he would expect.”"}
 ]}
],
up:[
 {t:"cr", line:"W: I was under the impression the conference was in March.", o:["It was, but they moved it to April.","I was impressed too.","March is a long month.","The conference is very big."], why:"She expresses a belief. Correcting it fits."},
 {t:"cr", line:"M: You don’t happen to know a good mechanic, do you?", o:["My cousin’s garage is excellent, actually.","I don’t happen to know.","My car is red.","Yes, I don’t."], why:"An indirect request for a recommendation."},
 {t:"cr", line:"W: I can’t believe how expensive rents have become.", o:["I know. Mine went up twenty percent this year.","I rent a car.","It’s become very sunny.","I believe you can."], why:"She complains. Agreeing with an example fits."},
 {t:"cr", line:"M: Shouldn’t someone tell the manager about the leak?", o:["I already sent her a message.","The manager is new.","It leaked yesterday.","Someone should tell me."], why:"He suggests an action. Saying it was done fits."},
 {t:"cr", line:"W: I’m having trouble getting used to the new schedule.", o:["It took me a couple of weeks too.","The schedule is on the wall.","I used it yesterday.","Trouble is bad."], why:"She has difficulty. Sharing a similar experience fits."},
 {t:"cr", line:"M: The keynote speaker has canceled at the last minute.", o:["Do we have anyone who could replace her?","She spoke very well.","The last minute is short.","The key is on the desk."], why:"He reports a problem. Asking about a solution fits."},
 {t:"cr", line:"W: I would’ve called, but my phone died.", o:["Don’t worry. I figured something had happened.","My phone is new.","Call me tomorrow.","It died last year."], why:"She apologizes. Reassuring her fits."},
 {t:"cr", line:"M: Isn’t it about time we updated the website?", o:["Definitely. Some of the information is two years old.","It’s about ten o’clock.","The website is online.","I updated my phone."], why:"He suggests an action. Agreeing with a reason fits."},
 {t:"conv", setting:"Listen to a conversation between a student and a writing center tutor.", lines:[
  "M: Hi. My professor said my essay was “descriptive rather than analytical.” I’m not sure what that means.",
  "W: Let’s look. In this paragraph, you describe what happened in the 1952 revolution, step by step. That’s description. Analysis would explain why it happened, or what it meant.",
  "M: But I need to describe the events so the reader understands.",
  "W: Some description, yes, but keep it short. Assume your reader knows the basic facts. Then spend most of each paragraph on your interpretation: causes, consequences, comparisons.",
  "M: So, less storytelling and more argument.",
  "W: Exactly. A useful test: after each paragraph, ask yourself, “So what?” If the paragraph doesn’t answer that, it needs more analysis."], qs:[
  {q:"What is the main problem with the student’s essay?", o:["It explains events but does not interpret them.","It contains incorrect historical facts.","It is too short.","It does not describe the events clearly."], why:"It describes “step by step” instead of explaining why or what it meant."},
  {q:"Why does the tutor suggest asking “So what?”", o:["To check whether a paragraph contains analysis","To find grammar mistakes","To decide which facts to include","To make the essay longer"], why:"“If the paragraph doesn’t answer that, it needs more analysis.”"}
 ]},
 {t:"ann", setting:"Listen to an announcement in a hospital.", lines:[
  "M: Good morning. This is a reminder for all visitors. To protect our patients, visiting hours in the intensive care unit are limited to two visitors per patient at a time, between three and five p.m. Children under twelve may not enter the unit. Please wash your hands at the station by the entrance before and after your visit. Flowers and plants are not allowed in the unit, but they may be left at the reception desk on the ground floor for staff to pass on to other wards."], qs:[
  {q:"What is the main purpose of the announcement?", o:["To explain the rules for visiting a hospital unit","To ask visitors to bring flowers","To announce new visiting hours for the whole hospital","To ask children to wait in reception"], why:"It explains visiting limits, hours, hygiene and items allowed."},
  {q:"What can be inferred about the flowers left at reception?", o:["They may be given to patients in other areas of the hospital.","They will be thrown away.","They will be sent back to the visitors.","They will be placed in the intensive care unit."], why:"Staff will “pass on” flowers “to other wards.”"}
 ]},
 {t:"talk", setting:"Listen to part of a talk in an art history class.", lines:[
  "W: Today I want to discuss how photography changed painting. When photography appeared in the 1830s and 40s, many painters were worried. For centuries, one of painting’s main jobs had been to record what things looked like: people, buildings, landscapes. Now a machine could do that faster, more cheaply and, people believed, more accurately.",
  "W: Some painters responded by competing with photography, producing extremely detailed, realistic works. But others went in the opposite direction. If a camera could capture appearances, then perhaps painting should capture something a camera couldn’t: light changing over a moment, an emotion, the artist’s own way of seeing. You can see this in Impressionism, with its quick brushstrokes and focus on light rather than precise detail.",
  "W: Interestingly, painters also learned from photography. Some photographs cut off figures at the edge of the frame, which looked strange at the time. Painters like Degas started using similar compositions. So photography didn’t simply threaten painting; it pushed it to redefine its purpose."], qs:[
  {q:"What is the talk mainly about?", o:["How painting responded to the arrival of photography","How the first cameras worked","Why Impressionism was unpopular","How to compose a good photograph"], why:"The professor explains how painters reacted to and learned from photography."},
  {q:"Why were some painters worried about photography?", o:["Cameras could record appearances more easily.","Photographs were more colorful than paintings.","Photographers earned more money.","Cameras were too difficult to use."], why:"A machine could record things “faster, more cheaply and … more accurately.”"},
  {q:"Why does the professor mention Degas?", o:["To give an example of a painter influenced by photography","To describe an artist who refused to use photography","To show that photographs were often badly composed","To introduce a famous photographer"], why:"Degas “started using similar compositions” to photographs."},
  {q:"What is the professor’s main conclusion?", o:["Photography helped painting find a new purpose.","Photography destroyed traditional painting.","Painting is more accurate than photography.","Painters should not learn from photographs."], why:"“It pushed it to redefine its purpose.”"}
 ]}
],
down:[
 {t:"cr", line:"W: Good morning. How can I help you?", o:["I’d like a coffee, please.","Good night.","I’m twenty.","It’s Monday."], why:"An offer of help. Making a request fits."},
 {t:"cr", line:"M: Is your house far from here?", o:["No, it’s just around the corner.","It’s a big house.","I have two houses.","I live with my parents."], why:"A yes/no question about distance."},
 {t:"cr", line:"W: What color is your car?", o:["It’s white.","It’s fast.","It’s in the garage.","It’s Japanese."], why:"A question about color."},
 {t:"cr", line:"M: When is the next bus?", o:["In ten minutes.","At the station.","Number 5.","It’s blue."], why:"“When” asks for a time."},
 {t:"cr", line:"W: Do you speak English?", o:["Yes, a little.","I’m English.","I speak tomorrow.","It’s easy."], why:"A yes/no question about ability."},
 {t:"cr", line:"M: Where are my keys?", o:["On the kitchen table.","They’re new.","At eight.","I have keys."], why:"“Where” asks for a place."},
 {t:"cr", line:"W: Why are you late?", o:["The bus was slow.","At nine.","I’m fine.","Yes, I am."], why:"“Why” asks for a reason."},
 {t:"cr", line:"M: Would you like to come to dinner?", o:["Yes, thank you!","I ate it.","It’s dinner time.","I’m from La Paz."], why:"An invitation. Accepting fits."},
 {t:"conv", setting:"Listen to a conversation at a post office.", lines:[
  "M: Hello. I want to send this package to Santa Cruz.",
  "W: OK. Let me weigh it. It’s two kilos. Normal or express?",
  "M: How long does normal take?",
  "W: About five days. Express takes two days, but it costs more.",
  "M: Normal is fine. It’s not urgent.",
  "W: That’s forty bolivianos, please."], qs:[
  {q:"Where is the man sending the package?", o:["To Santa Cruz","To La Paz","To another country","To his office"], why:"“I want to send this package to Santa Cruz.”"},
  {q:"Why does the man choose normal delivery?", o:["The package is not urgent.","Express is not available.","Normal is faster.","The package is heavy."], why:"“Normal is fine. It’s not urgent.”"}
 ]},
 {t:"ann", setting:"Listen to an announcement at a park.", lines:[
  "W: Hello, visitors. The park closes at six o’clock today. Please take your trash with you or use the bins near the exit. Dogs must be on a leash at all times. Thank you and have a nice day."], qs:[
  {q:"When does the park close today?", o:["At six o’clock","At five o’clock","At eight o’clock","It does not close."], why:"“The park closes at six o’clock today.”"},
  {q:"What must dog owners do?", o:["Keep their dogs on a leash","Leave their dogs at home","Wash their dogs","Feed their dogs at the exit"], why:"“Dogs must be on a leash at all times.”"}
 ]},
 {t:"talk", setting:"Listen to part of a talk in a biology class.", lines:[
  "W: Today we’re talking about frogs. Frogs live in water and on land. Most frogs start their life in water as tadpoles. Tadpoles look like small fish, with a tail and no legs.",
  "W: Slowly, the tadpole changes. First it grows back legs, then front legs. Its tail gets shorter and shorter until it disappears. Then it can leave the water and live on land as a frog. This change is called metamorphosis. It can take a few weeks or a few months. Frogs also breathe in a special way: they can breathe through their skin."], qs:[
  {q:"What is the talk mainly about?", o:["How tadpoles become frogs","Where fish live","How to catch frogs","Why frogs are green"], why:"The professor explains frog metamorphosis."},
  {q:"What does a tadpole look like?", o:["A small fish with a tail","A small frog","A bird","A snake"], why:"“Tadpoles look like small fish, with a tail and no legs.”"},
  {q:"What happens to the tadpole’s tail?", o:["It disappears.","It gets longer.","It becomes a leg.","It changes color."], why:"“Its tail gets shorter and shorter until it disappears.”"},
  {q:"What is special about how frogs breathe?", o:["They can breathe through their skin.","They breathe only in water.","They never breathe.","They breathe through their tail."], why:"“They can breathe through their skin.”"}
 ]}
]
},

writing:{
 bas:[
  {ctx:"Why are you studying so hard?", parts:["=I","need","a","high","score","to","=get the scholarship."]},
  {ctx:"How did the interview go?", parts:["=It","went","better","than","I","had","=hoped."]},
  {ctx:"What did your brother ask you?", parts:["=He","asked","if","I","could","lend","=him some money."], why:"Reported yes/no question: <i>asked if I could</i>."},
  {ctx:"Will the concert be outdoors?", parts:["=It","will,","unless","it","rains","too","=heavily."]},
  {ctx:"Who repaired your bicycle?", parts:["=I","had","it","repaired","at","the","=shop near my house."], why:"Causative: <i>had it repaired</i>."},
  {ctx:"Have you found an apartment yet?", parts:["=We","have","been","looking","for","two","=months now."]},
  {ctx:"Which teacher do you like most?", parts:["=The","one","who","teaches","us","history","=is fantastic."]},
  {ctx:"Do you remember where we parked?", parts:["=I","can’t","remember","where","we","left","=the car."], why:"Statement order after <i>remember</i>: <i>where we left</i>."},
  {ctx:"Why is the museum so crowded today?", parts:["=Entrance","is","free","on","the","first","=Sunday of the month."]},
  {ctx:"What would you change about your city?", parts:["=I","would","build","more","parks","for","=children."]}
 ],
 email:{
  scenario:"<p>You recently started a new job, and your company is organizing a volunteer day to clean a park in your neighborhood. The organizer, Ms. Benítez, has asked employees who know the area to help plan the event. You live near the park and want to participate.</p>",
  reader:"the event organizer, Ms. Benítez",
  bullets:["Say that you would like to help and why.","Give some useful information about the park.","Suggest one idea to make the day successful."],
  to:"m.benitez@empresa.com", subject:"Park clean-up day",
  model:"<p>Dear Ms. Benítez,</p><p>I read your message about the volunteer day, and I would be very happy to help with the planning. I have lived next to Parque Urbano for six years, and I walk my dog there every morning, so I know the area well and care about it.</p><p>There are a few things that might be useful to know. The most trash collects near the small lake and along the fence by the bus stop, so those areas need the most volunteers. Also, the park has only two public bins, which are usually full by midday, so we should bring large bags and arrange for the municipal truck to collect them in the afternoon.</p><p>My suggestion is to invite local residents and schools to join us. Many neighbors complain about the trash, and I think they would be glad to help. We could put a poster at the park entrance a week before the event.</p><p>Please let me know if there is anything else I can do.</p><p>Best regards,<br>Sebastián Cruz</p>"
 },
 disc:{
  course:"economics", prof:"Dr. Villarroel",
  question:"<p>Some countries are testing a four-day work week, in which employees work four days but receive the same salary as before. Supporters say workers become more productive and happier. Critics say businesses will lose money and some services will suffer. Do you think a four-day work week is a good idea? Why or why not?</p>",
  posts:[["Gabriela","I support it. Studies in several countries showed that productivity stayed the same or even improved, and employees took fewer sick days. People with more rest work better, so companies don’t really lose anything."],["Martín","It might work for office jobs, but what about hospitals, schools or shops? They need people every day. If workers have an extra day off, these businesses would have to hire more people, which would increase prices for everyone."]],
  model:"<p>I think a four-day week is a good idea for many jobs, but it should not be a single rule for everyone, which is why Martín’s point is important. Gabriela is right that in many offices people waste a lot of time in long meetings and unnecessary emails. When a company in my city tried the four-day week, managers cut meetings to thirty minutes, and the team finished the same work in less time. However, a hospital or a supermarket cannot simply close one day a week. For these sectors, a better option would be shorter shifts or a rotating extra day off, so services stay open while workers still get more rest. In my view, governments should encourage flexible schedules and let each sector find the system that suits it.</p>"
 }
},

speaking:{
 lr:{setting:"You are starting a job at a university cafeteria. Listen to the manager and repeat what he says.", items:[
  "Please wash your hands before you start work.",
  "The menu changes every Monday morning.",
  "Students can pay with cash or their student card.",
  "Vegetarian dishes are marked with a green label.",
  "If a customer has a food allergy, ask the cook before serving.",
  "Clean tables quickly during lunchtime, because it gets very busy.",
  "At the end of the day, any food that has not been sold is given to a local shelter instead of being thrown away."
 ]},
 iv:{topic:"A research study about technology and learning", intro:"You have agreed to take part in a study about how people use technology to learn. A researcher will interview you online.", qs:[
  "Thank you for joining. To begin, what technology do you use most often for studying or learning new things?",
  "Some people prefer to learn in a classroom with a teacher, while others prefer online courses they can take at home. Which do you prefer, and why?",
  "Many students now use artificial intelligence tools to help with their homework. Do you think this is helpful or harmful? Why?",
  "Final question. Some people think that children should not use tablets or computers until they are older, while others think early use prepares them for the future. What is your opinion?"
 ], models:[
  "I use my phone the most, mainly for language apps and videos. Every morning on the bus, I spend about fifteen minutes practicing English vocabulary with an app. When I don’t understand something in class, I usually look for a short video that explains it in a different way. My laptop is mostly for writing assignments.",
  "I prefer a classroom, at least for difficult subjects. With a teacher, I can ask questions immediately and see how other students think. Online courses are convenient, and I’ve taken a few, but I often lose motivation after the first weeks. For me, having a fixed schedule and classmates helps me stay focused.",
  "I think it can be both. AI tools are helpful when you use them to understand something, for example asking for an explanation or checking your grammar. But if students just copy the answers, they don’t learn anything, and they’ll have problems in exams. So I think teachers should teach students how to use these tools responsibly instead of simply banning them.",
  "I think very young children should use them only a little. Small children learn best by playing, talking and moving, and too much screen time can affect their sleep and attention. However, older children need to learn digital skills, because they’ll use technology in almost every job. So I’d say limited use before age seven, and more as they grow up, with parents watching what they do."
 ]}
}
};
