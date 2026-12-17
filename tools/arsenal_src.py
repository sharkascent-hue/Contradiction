"""Source for content/arsenal.json: the debate arsenal (Christian side, Orthodox-friendly).

D(...) = a common objection and the reply. A(...) = a question to put to the other side.
Fields: id, cat, claim/ask, say (what to say out loud), back = [(if they say, you say)], refs.
Run: python3 tools/arsenal_src.py  (writes content/arsenal.json; tools/check_arsenal.py verifies every reference)
"""
import json, os

DEF, ATT = [], []
def D(id, cat, claim, say, back, refs, tags=""):
    DEF.append(dict(id=id, cat=cat, claim=claim, say=say, back=[dict(they=a, you=b) for a, b in back], refs=refs, tags=tags))
def A(id, cat, ask, why, back, refs, tags=""):
    ATT.append(dict(id=id, cat=cat, ask=ask, why=why, back=[dict(they=a, you=b) for a, b in back], refs=refs, tags=tags))

# ======================= DEFENCE: Jesus' deity =======================
D("never-said-god", "Jesus is God", "Jesus never said \"I am God, worship me\".",
  "He said it in the language of his day, and his enemies understood it. \"Before Abraham was, I AM\" (John 8:58), taking God's name from Exodus 3:14, and they picked up stones. \"I and the Father are one\" (John 10:30): they tried to stone him \"because you, being a man, make yourself God\" (10:33). He forgave sins (Mark 2:5-7) and accepted worship (John 20:28; Matthew 14:33). Does the Quran ever quote Muhammad saying \"I am a prophet\" in those exact words, or do you accept what his words meant?",
  [("He meant he was one in purpose.", "Then why did they want to stone him for blasphemy, and why didn't he correct them? In John 10:33 they say exactly what they heard: you make yourself God."),
   ("I AM just means 'I existed'.", "In John 8:58 he doesn't say 'I was', he says 'I AM', present tense, the divine name. That's why they took up stones in verse 59.")],
  ["John 8:58", "Exodus 3:14", "John 10:30", "John 10:33", "Mark 2:5", "John 20:28", "Matthew 14:33"], "i am god worship claim deity")
D("prayed", "Jesus is God", "Jesus prayed, so he can't be God. Who was he praying to?",
  "He prayed to the Father, as the Son, and as a real man. Christians never said Jesus is the Father. We say the Son became man (John 1:14), so of course he prays, eats and sleeps as a man. A man praying is exactly what the incarnation predicts. The question isn't 'did he pray?' but 'who else accepts worship and forgives sins?' (John 20:28; Mark 2:7).",
  [("God doesn't need to pray.", "In his divine nature, no. He took a human nature (Philippians 2:7), and a real human prays. Two natures, one person.")],
  ["John 1:14", "Philippians 2:7", "John 17:5", "John 20:28", "Mark 2:7"], "pray prayer who did he pray to")
D("father-greater", "Jesus is God", "John 14:28: \"The Father is greater than I.\"",
  "Greater (meizon) in rank, not better in nature. Your dad is greater than you, but he isn't more human than you. The Father is the source, the Son is begotten from him with the same nature. Same Gospel: \"I and the Father are one\" (John 10:30), and they wanted to kill him for \"making himself equal with God\" (John 5:18). Philippians 2:6-7: equal with God by nature, and he humbled himself as a servant.",
  [("Greater means he's not God.", "Hebrews 1:4 says the Son became 'better' (kreitton) than angels; 'greater' is position, 'better' is nature. Gregory of Nazianzus: the Father is greater as cause, not in nature.")],
  ["John 14:28", "John 10:30", "John 5:18", "Philippians 2:6", "Philippians 2:7"], "greater than i")
D("the-hour", "Jesus is God", "Jesus didn't know the Hour (Mark 13:32), so he isn't all-knowing God.",
  "He spoke as a man, with a real human mind that grew in wisdom (Luke 2:52). As God he knows all things: \"Lord, you know everything\" (John 21:17; 16:30). And look at the order in Mark 13:32: no human, not the angels, not the Son. He ranks himself above every angel. And in the hadith of Jibril (Bukhari 50) Muhammad says he knows no more about the Hour than the questioner. If not knowing the Hour disproves Jesus, what does it do to Muhammad?",
  [("Acts 1:7, after the resurrection he still didn't know.", "He says 'it is not for YOU to know', not 'I don't know'. And days before, Matthew 28:18: 'all authority in heaven and on earth has been given to me.'")],
  ["Mark 13:32", "Luke 2:52", "John 21:17", "John 16:30", "Acts 1:7", "Matthew 28:18", "Bukhari 50"], "hour day knowledge")
D("why-call-good", "Jesus is God", "\"Why do you call me good? No one is good except God alone\" (Mark 10:18).",
  "It's a question, not a denial. He makes the man think: if only God is good, and you call me good... Then he tells him to sell everything and follow HIM (10:21), putting himself in God's place. Jesus elsewhere says \"I am the good shepherd\" (John 10:11) and \"which of you convicts me of sin?\" (John 8:46).",
  [("He was correcting him.", "Then why does he immediately say 'come, follow me' as the way to eternal life? A mere prophet points to God; Jesus points to himself.")],
  ["Mark 10:18", "Mark 10:21", "John 10:11", "John 8:46"], "good teacher")
D("god-not-man", "Jesus is God", "Numbers 23:19: \"God is not a man.\" So Jesus can't be God.",
  "Read the rest: \"that he should lie, or a son of man, that he should change his mind.\" It's about God not lying like men lie. It doesn't forbid God taking on human nature. The same Bible says the child born will be called \"Mighty God\" (Isaiah 9:6) and \"the Word became flesh\" (John 1:14). And your Quran has Allah speak to Moses from a tree (28:30). If God can speak through a bush, why can't he take a human nature?",
  [("Hosea 11:9, 'I am God and not man'.", "Same point: God's mercy is not like man's anger. It's about character, not a ban on the incarnation.")],
  ["Numbers 23:19", "Hosea 11:9", "Isaiah 9:6", "John 1:14", "Quran 28:30"], "not a man")
D("god-die", "Jesus is God", "God can't die. If Jesus died, he isn't God.",
  "Agreed, the divine nature can't die. Jesus died in his human nature: his human soul left his human body. The person who died is God the Son, but he died as a man. That's why Acts 20:28 speaks of the Church 'which he purchased with his own blood', and the Council of 553 says one of the Trinity suffered in the flesh. And he didn't stay dead: \"I was dead, and behold, I am alive forever\" (Revelation 1:18).",
  [("Who ran the universe while he was dead?", "His divine nature never stopped: 'in him all things hold together' (Colossians 1:17). Two natures, one person.")],
  ["Acts 20:28", "Revelation 1:18", "Colossians 1:17", "Philippians 2:8"], "die death dead god")
D("ate-slept", "Jesus is God", "Jesus ate, slept and got tired. God doesn't (Quran 2:255).",
  "Agreed, God's divine nature never sleeps. Jesus took a real human nature, and in it he ate and slept. That's what 'the Word became flesh' means (John 1:14). The same Jesus who slept in the boat got up and the wind and sea obeyed him (Mark 4:39-41): 'who then is this?'",
  [("So he had two minds?", "One person, two natures, each with its own operation: Constantinople III (681). That's exactly the Orthodox faith.")],
  ["John 1:14", "Mark 4:39", "Mark 4:41"], "sleep eat tired")
D("my-god-your-god", "Jesus is God", "John 20:17: \"I am ascending to my God and your God.\" Jesus has a God.",
  "As a man he does. And he says 'MY Father and YOUR Father', never 'OUR Father' with the disciples: he is Son by nature, they are sons by adoption (Galatians 4:5). Eight verses later Thomas says to him 'My Lord and my God' (John 20:28), and Jesus accepts it.",
  [("Thomas was just shocked, 'Oh my God!'", "The Greek says 'Thomas answered HIM: my Lord and my God'. It's addressed to Jesus, and Jesus blesses it in the next verse.")],
  ["John 20:17", "John 20:28", "John 20:29", "Galatians 4:5"], "my god and your god ascending")
D("only-true-god", "Jesus is God", "John 17:3: \"the only true God, and Jesus Christ whom you sent.\"",
  "'Only true God' is contrasted with false gods, not with the Son. Two verses later: 'glorify me with the glory I had with you before the world existed' (17:5). God shares his glory with no one (Isaiah 42:8). And the same writer calls Jesus 'the true God and eternal life' (1 John 5:20).",
  [("Being sent means he's lower.", "Sent from where? From heaven, before the world existed (17:5). A creature can't have had God's glory before creation.")],
  ["John 17:3", "John 17:5", "Isaiah 42:8", "1 John 5:20"], "only true god sent")
D("worship-bowing", "Jesus is God", "People 'worshipped' Jesus means they just bowed (proskuneo).",
  "Then look at who refuses it. Peter refuses Cornelius bowing to him (Acts 10:25-26), the angel refuses John twice: 'worship God' (Revelation 19:10; 22:8-9). Jesus never refuses. And in Revelation 5:13-14 every creature gives the Lamb the same worship as the One on the throne.",
  [("Jesus told Satan to worship God only.", "Yes, Matthew 4:10, and then he accepts worship himself (Matthew 14:33; 28:9). Either he broke his own rule or he is God.")],
  ["Acts 10:25", "Acts 10:26", "Revelation 19:10", "Revelation 22:9", "Revelation 5:13", "Matthew 4:10", "Matthew 14:33", "Matthew 28:9"], "proskuneo bow worship")
D("a-god", "Jesus is God", "John 1:1 says 'the Word was a god' (no article).",
  "In Greek, theos without the article in front of the verb describes what the Word is: the Word was God in nature. The same chapter uses theos without the article for the Father (1:6, 1:13, 1:18) and nobody translates 'a god' there. Verse 3: everything that was made came through him, so he isn't made.",
  [("The Jehovah's Witness Bible says 'a god'.", "Then John is a polytheist, with a big God and a little god, which no Jew or Muslim accepts.")],
  ["John 1:1", "John 1:3", "John 1:6", "John 1:18"], "a god jehovah witness")
D("firstborn", "Jesus is God", "Colossians 1:15 calls him 'firstborn of all creation', so he was created.",
  "Firstborn means rank, the heir. Israel is God's firstborn (Exodus 4:22), David is made firstborn though he was the youngest (Psalm 89:27). The next verse: 'by him ALL things were created' (1:16). If he created all things, he isn't one of them.",
  [("Proverbs 8:22, wisdom was 'created'.", "Proverbs 8 is a poem about God's wisdom, which was never absent. God was never without his wisdom, just as the Father was never without his Word.")],
  ["Colossians 1:15", "Colossians 1:16", "Exodus 4:22", "Psalm 89:27", "Proverbs 8:22"], "firstborn created")
D("son-of-god-title", "Jesus is God", "'Son of God' just means a righteous person. Israel and Adam are called sons of God.",
  "Jesus is 'the ONLY begotten Son' (John 1:18; 3:16), not one son among many. When he called God his own Father, the Jews understood he was 'making himself equal with God' (John 5:18). And at his trial, 'Son of the Blessed' plus 'coming on the clouds' (Mark 14:61-64) got him condemned for blasphemy.",
  [("Muhammad was never called a son.", "Right, and neither was any prophet in the way Jesus is. That's the point: he's unique.")],
  ["John 1:18", "John 3:16", "John 5:18", "Mark 14:61", "Mark 14:62", "Mark 14:64"], "son of god title")
D("servant-prophet", "Jesus is God", "Jesus is called a servant and a prophet, so he's just a prophet.",
  "He is a prophet, and a servant, as a man. Philippians 2:6-7: being in the form of God, he took the form of a servant. Isaiah's servant 'bears the sin of many' (Isaiah 53:12), which no mere prophet can do. A prophet says 'thus says the LORD'; Jesus says 'but I say to you' (Matthew 5:22).",
  [("Acts 3:13 calls him servant.", "Same book: 'you killed the Author of life' (Acts 3:15).")],
  ["Philippians 2:6", "Philippians 2:7", "Isaiah 53:12", "Matthew 5:22", "Acts 3:15"], "servant prophet only")

# ======================= DEFENCE: Trinity =======================
D("three-gods", "Trinity", "You believe in three gods.",
  "No. One God, one being (Deuteronomy 6:4, which Jesus quotes in Mark 12:29). Three persons share that one being: one 'what', three 'who's. Three gods would mean three separate beings with three wills acting separately, and we reject that. Jesus baptizes into the singular NAME of Father, Son and Spirit (Matthew 28:19). Which Christian creed says three gods?",
  [("1+1+1=3.", "That's adding three beings. We have one being. You're adding up something we never said."),
   ("Father is God, Son is God, so two gods.", "'God' there means they each have the one divine nature, not that each is a separate being. Count beings, not the word 'God'.")],
  ["Deuteronomy 6:4", "Mark 12:29", "Matthew 28:19"], "three gods polytheism trinity count")
D("word-trinity", "Trinity", "The word 'Trinity' isn't in the Bible.",
  "True, and neither is the word 'tawhid' in the Quran. A word summarises what the text teaches. The Bible teaches one God (Deuteronomy 6:4), the Father is God, the Son is God (John 1:1; 20:28), the Spirit is God (Acts 5:3-4), and they are distinct (Matthew 3:16-17). 'Trinity' is the name for that.",
  [("It was invented at Nicaea in 325.", "Nicaea defended what Christians already believed: Ignatius (around 110 AD) calls Jesus 'our God' and Justin and Tertullian speak of Father, Son and Spirit before 200.")],
  ["Deuteronomy 6:4", "John 1:1", "John 20:28", "Acts 5:3", "Acts 5:4", "Matthew 3:16", "Matthew 3:17"], "word trinity not in bible tawhid")
D("comma", "Trinity", "1 John 5:7 (the Father, the Word and the Holy Spirit, these three are one) was added later.",
  "Correct, the 'Johannine Comma' isn't in the early Greek manuscripts, and modern Bibles footnote it. We don't need it. The Trinity is taught in Matthew 28:19, 2 Corinthians 13:14, John 1:1 and 20:28, without that verse. Honest Christians admit the addition; can you admit the Quran's missing verses (Muslim 1452)?",
  [("So the Bible was corrupted.", "A late addition we can identify by comparing thousands of manuscripts is proof the text is preserved, not lost. We know exactly what was original.")],
  ["1 John 5:7", "Matthew 28:19", "2 Corinthians 13:14", "Muslim 1452"], "johannine comma 1 john 5:7")
D("spirit-gabriel", "Trinity", "The Holy Spirit is just the angel Gabriel.",
  "In Acts 5:3-4 lying to the Holy Spirit is lying to God. The Spirit searches the depths of God (1 Corinthians 2:10-11), is everywhere (Psalm 139:7), and is in the baptismal Name with the Father and Son (Matthew 28:19). In Luke 1:26-35 Gabriel and the Holy Spirit are two different persons in the same scene: Gabriel tells Mary the Holy Spirit will come upon her.",
  [("The Quran calls Gabriel the holy spirit.", "That's the Quran's usage (16:102), not the Bible's. In the Bible, Gabriel announces and the Spirit overshadows.")],
  ["Acts 5:3", "Acts 5:4", "1 Corinthians 2:10", "Psalm 139:7", "Matthew 28:19", "Luke 1:35", "Quran 16:102"], "holy spirit gabriel jibril")
D("only-saviour", "Trinity", "Isaiah 43:11: 'Beside me there is no saviour.' So Jesus isn't Saviour.",
  "Then why does the Father send the Son 'to be the Saviour of the world' (1 John 4:14)? Why do the apostles call Jesus 'our great God and Saviour' (Titus 2:13; 2 Peter 1:1)? 'Beside me' means no other god; the Son isn't another god, he's in the Father (John 14:10). And Paul takes Isaiah 45:23, 'to me every knee shall bow', and applies it to Jesus (Philippians 2:10).",
  [("Who is speaking in Isaiah 43? Name the person.", "The LORD, the one God. If you want a person: the Father. And the Father calls the Son God in Hebrews 1:8.")],
  ["Isaiah 43:11", "1 John 4:14", "Titus 2:13", "2 Peter 1:1", "John 14:10", "Isaiah 45:23", "Philippians 2:10", "Hebrews 1:8"], "saviour isaiah 43")
D("singular-i", "Trinity", "God says 'I', singular, so he's one person.",
  "Singular, because God is one being. But the same God says 'Let US make man in OUR image' (Genesis 1:26) and 'who will go for US?' (Isaiah 6:8). Your Quran uses 'We' for Allah constantly ('We sent down the Quran', 97:1) and you say that doesn't mean many gods. Grammar doesn't settle it either way.",
  [("'We' is the plural of majesty.", "Fine. Then 'I' doesn't prove one person either.")],
  ["Genesis 1:26", "Isaiah 6:8", "Quran 97:1"], "singular plural we us")
D("trinity-illogical", "Trinity", "The Trinity is illogical.",
  "Show me the contradiction. A contradiction is A and not-A in the same sense. We don't say one God and three Gods, or one person and three persons. We say one being, three persons. Different things, no contradiction. 'I can't picture it' isn't 'illogical': can you picture Allah hearing every prayer at once, or his uncreated speech being neither Allah nor other than Allah?",
  [("It's beyond reason, so it's false.", "Beyond full understanding isn't against reason. If God is infinite, of course he's bigger than our heads.")],
  [], "illogical contradiction reason")
D("distinct-separate", "Trinity", "If the Father didn't die but Jesus did, they're separate: two gods.",
  "Distinct, not separate. Separate means one could exist without the other, each has its own will, and each acts on its own. None of those is true of the Trinity: never apart (John 1:1), one will, one action. Only the Son took a human nature, so only the Son could die, in that human nature. That's a difference of person, not of being.",
  [("So Jesus acted on his own.", "No. The Father sent him, the Son came, the Spirit formed his body (Luke 1:35). One act of the one God.")],
  ["John 1:1", "Luke 1:35", "John 5:19"], "separate distinct apples counting")

# ======================= DEFENCE: Crucifixion =======================
D("not-crucified", "Crucifixion", "Jesus wasn't crucified, it was made to appear so (Quran 4:157).",
  "Every source from the time says he was: the four Gospels, Paul quoting a creed from within a few years (1 Corinthians 15:3-4), the Roman Tacitus (Annals 15.44), the Jewish Josephus. Even sceptical scholars like Bart Ehrman call it one of the most certain facts about Jesus. The only denial is one verse written 600 years later. And if God made someone look like Jesus, God deceived his own mother, his disciples and the whole world, and let Christianity start from his trick.",
  [("God can do anything.", "Can God deceive? Your Quran calls Allah 'the best of planners' (3:54). Is the plan to fool Mary at the foot of the cross?")],
  ["Quran 4:157", "1 Corinthians 15:3", "1 Corinthians 15:4", "Quran 3:54"], "crucified 4:157 appear substitution")
D("heb-5-7", "Crucifixion", "Hebrews 5:7: he begged to be saved from death, so he isn't the Saviour.",
  "Finish the verse: 'and he was heard'. God answered by raising him: 'it was impossible for death to keep its hold on him' (Acts 2:24). Two verses later he 'became the source of eternal salvation' (Hebrews 5:9). He prayed as a man 'in the days of his flesh'. The Father didn't stop the death, he beat it.",
  [("Who could save him from death? Name him.", "The Father. Answered. He was heard, and he rose.")],
  ["Hebrews 5:7", "Hebrews 5:9", "Acts 2:24"], "hebrews 5:7 save from death")
D("psalm-91", "Crucifixion", "Psalm 91 promises angels will protect him, so God wouldn't let him die.",
  "That's the verse Satan quoted to Jesus in Matthew 4:6, and Jesus rejected that use of it. It's for 'whoever' trusts God (91:1), and it says 'I will be with him IN trouble' (91:15): trouble first, then deliverance. That's the cross, then the resurrection.",
  [("God promised to deliver him.", "And he did: 'I will show him my salvation' (91:16). Deliverance means death doesn't win, not that it never comes.")],
  ["Psalm 91:11", "Matthew 4:6", "Matthew 4:7", "Psalm 91:15", "Psalm 91:16"], "psalm 91 angels protect")
D("psalm-34", "Crucifixion", "Psalm 34: God saves the righteous from all troubles, so Jesus wasn't killed.",
  "Read two lines on: 'Many are the afflictions of the righteous, but the LORD delivers him out of them all' (34:19). Then verse 20: 'not one of his bones will be broken', which John 19:36 says was fulfilled AT the cross. You're reading a crucifixion prophecy.",
  [("Then did the prophets die?", "Yes: Uriah (Jeremiah 26:23), Zechariah (2 Chronicles 24:21; Matthew 23:35), and the Quran says prophets were killed (3:21).")],
  ["Psalm 34:19", "Psalm 34:20", "John 19:36", "Jeremiah 26:23", "2 Chronicles 24:21", "Quran 3:21"], "psalm 34 bones")
D("father-lied", "Crucifixion", "If Jesus asked to be spared and died, the Father failed him or lied.",
  "Jesus made it conditional: 'if you are willing, yet not my will but yours' (Luke 22:42), and the Father's will was done. A prayer not granted doesn't make God a liar: David begged for his child's life and the child died (2 Samuel 12:16-22); Noah asked for his son and he drowned (Quran 11:45-46). Jesus came for that hour (John 12:27) and endured the cross 'for the joy set before him' (Hebrews 12:2).",
  [("I don't care about the resurrection, I asked not to die.", "That's you, not Jesus. Hebrews 12:2: he went through it BECAUSE of what came after.")],
  ["Luke 22:42", "2 Samuel 12:22", "2 Samuel 12:18", "Quran 11:45", "John 12:27", "Hebrews 12:2"], "father lied failed promise prayer")
D("forsaken", "Crucifixion", "'My God, my God, why have you forsaken me?' So he wasn't God, and God left him.",
  "He's praying Psalm 22, quoting its first line as Jews did to cite the whole psalm. It describes the crucifixion (pierced hands and feet, lots cast for clothes) and then says God 'has not hidden his face from him, but heard when he cried' (22:24). Jesus said 'I am not alone, for the Father is with me' (John 16:32). The Father never turned away; that's Orthodox and Catholic teaching (Catechism 603).",
  [("He cried out in despair.", "His last words are 'Father, into your hands I commit my spirit' (Luke 23:46). That's trust, not despair.")],
  ["Matthew 27:46", "Psalm 22:1", "Psalm 22:16", "Psalm 22:18", "Psalm 22:24", "John 16:32", "Luke 23:46"], "forsaken eli eli psalm 22 looked away")
D("innocent-guilty", "Crucifixion", "Ezekiel 18:20: the son won't bear the father's sin. So the innocent can't die for the guilty.",
  "Ezekiel 18 is about God not punishing children for their parents' crimes. The cross is different: someone who volunteers to pay. 'No one takes my life, I lay it down myself' (John 10:18). Only an innocent can stand in for the guilty: the Passover lamb had to be without blemish (Exodus 12:5); Christ suffered 'the righteous for the unrighteous' (1 Peter 3:18). Isaiah 53:6: 'the LORD laid on him the iniquity of us all.'",
  [("It's unfair.", "A judge who sentences you, then pays your fine himself, isn't unfair. That's justice and mercy at once, and the judge is God himself."),
   ("Deuteronomy 24:16.", "Same point as Ezekiel 18: about courts punishing families. Isaiah 53 is about a willing substitute.")],
  ["Ezekiel 18:20", "Deuteronomy 24:16", "John 10:18", "Exodus 12:5", "1 Peter 3:18", "Isaiah 53:6", "Isaiah 53:10"], "innocent guilty ezekiel 18 unfair atonement")
D("devils-will", "Crucifixion", "John 8:44: the killers did the devil's will, so the cross wasn't God's will.",
  "Both are true in one verse: delivered up 'by the definite plan and foreknowledge of God', and crucified 'by the hands of lawless men' (Acts 2:23). The men chose freely and are guilty; God turned their evil into salvation: 'you meant evil against me, but God meant it for good' (Genesis 50:20). Isaiah 53:10: 'it was the LORD's will to crush him.'",
  [("So God made them do evil? James 1:13 says God tempts no one.", "Not the way you put it. They were tempted by their own desire (James 1:14). God planned the cross; they chose the sin. And your own Muslim 8 says believe in Allah's decree, the good and the bad of it.")],
  ["John 8:44", "Acts 2:23", "Genesis 50:20", "Isaiah 53:10", "James 1:13", "James 1:14", "Acts 4:27", "Acts 4:28"], "devil will plan whose plan")
D("jonah", "Crucifixion", "Jonah was alive in the fish, so Jesus was alive in the tomb (Matthew 12:40).",
  "The sign is the three days and the coming out, not whether he was alive inside. Jonah himself prays 'from the belly of Sheol' (Jonah 2:2), the place of the dead. And Jesus repeatedly says the Son of Man will be killed and rise on the third day (Matthew 16:21). You can't be raised if you didn't die.",
  [("Three days and three nights doesn't fit Friday to Sunday.", "It's a Jewish idiom for parts of three days; Esther 4:16 and 5:1 use it the same way.")],
  ["Matthew 12:40", "Jonah 2:2", "Matthew 16:21", "Esther 4:16", "Esther 5:1"], "jonah sign of jonah alive")

# ======================= DEFENCE: Bible reliability =======================
D("corrupted", "Bible", "The Bible has been corrupted.",
  "When? We have complete Bibles from the 300s (Codex Sinaiticus, Vaticanus), centuries before Muhammad, and thousands of earlier fragments. They teach the same crucifixion and the same Son. If it was corrupted before Muhammad, why does the Quran tell Christians to judge by it (5:47)? If after, show me the change in the manuscripts. And the Quran says no one can change Allah's words (6:115).",
  [("Ibn Abbas said they changed the book (Bukhari 7363).", "That's one companion's opinion against the Quran itself (5:47, 10:94; 6:115). And the Bibles he'd have meant are the same ones we still have from before Islam.")],
  ["Quran 5:47", "Quran 6:115", "Quran 10:94", "Bukhari 7363"], "corrupted tahrif changed bible")
D("contradictions", "Bible", "The Bible has thousands of contradictions.",
  "Name the one you think is strongest. Most are different details from different witnesses, which is what honest testimony looks like. Police get suspicious when four witnesses tell the same story word for word. Differences in detail aren't contradictions unless both can't be true at once.",
  [("How many angels at the tomb, one or two?", "If there were two, there was one. Mark and Matthew mention the one who spoke; Luke and John mention both. That's not a contradiction.")],
  [], "contradiction contradictions")
D("variants", "Bible", "There are hundreds of thousands of variants in New Testament manuscripts.",
  "Because there are over 5,000 Greek manuscripts. The more copies, the more spelling slips to count. The vast majority are spelling and word order, and none changes a doctrine. Compare: Uthman burned the other Quran copies (Bukhari 4987), so the variants were destroyed instead of studied. And the Quran still has different readings today (Hafs and Warsh).",
  [("So you admit changes.", "Copying slips we can see and correct, because we kept the copies. You can't check yours because they were burned.")],
  ["Bukhari 4987"], "variants manuscripts errors")
D("paul", "Bible", "Paul invented Christianity and changed Jesus' message.",
  "Paul went to Jerusalem and Peter, James and John approved his gospel (Galatians 2:9). James and the apostles back him in Acts 15. Peter calls his letters Scripture (2 Peter 3:15-16). And the core of Paul's gospel, Jesus died for our sins and rose, he says he 'received' from those before him (1 Corinthians 15:3), within a few years of the cross.",
  [("Paul never met Jesus.", "He met the risen Jesus (Acts 9) and then checked his gospel with the apostles who walked with him (Galatians 1:18; 2:2).")],
  ["Galatians 2:9", "2 Peter 3:15", "2 Peter 3:16", "1 Corinthians 15:3", "Galatians 1:18"], "paul invented")
D("anonymous", "Bible", "The Gospels are anonymous; we don't know who wrote them.",
  "Every early source names the same four authors: Papias (around 120), Irenaeus (around 180). There are no rival names in any manuscript. Two were not apostles (Mark, Luke), which no forger would choose. And the Quran itself was collected by others after Muhammad's death (Bukhari 4986).",
  [("The titles were added later.", "Then why is there no manuscript with a different name, and no early writer who disagrees?")],
  ["Bukhari 4986"], "anonymous authors gospels")
D("injil-lost", "Bible", "We believe in the Injil given to Jesus, not your four Gospels.",
  "Then show me one page of it. There isn't a single manuscript of any other Injil in history. The Quran says Christians of Muhammad's time HAD the Injil and should judge by it (5:47), that they 'find him written in the Torah and the Injil which are with them' (7:157). With them, in the 600s. The only Gospels they had were ours.",
  [("Absence of evidence isn't evidence of absence.", "Here it is: the Quran makes a positive claim the Injil was in their hands. If true, we'd find it. We find only the four Gospels.")],
  ["Quran 5:47", "Quran 7:157", "Quran 5:68"], "injil lost gospel")
D("barnabas", "Bible", "The Gospel of Barnabas tells the true story.",
  "It's a medieval forgery. The earliest copies are from the 1500s, in Italian and Spanish. It has Jesus deny being the Messiah while calling Muhammad the Messiah, which contradicts the Quran itself (3:45 calls Jesus al-Masih). It mentions the Jubilee every 100 years, a rule from 1300 AD. No early Christian or Muslim quotes it.",
  [("The Church hid it.", "Then why do even Muslim scholars reject it? It contradicts the Quran on who the Messiah is.")],
  ["Quran 3:45"], "barnabas")
D("nicaea-books", "Bible", "The Council of Nicaea chose which books went into the Bible.",
  "Nicaea never discussed the canon; it dealt with Arius and the date of Easter. The four Gospels were already recognised by Irenaeus around 180 AD, a century and a half earlier. The canon was recognised, not invented.",
  [], [], "nicaea canon books chosen")

# ======================= DEFENCE: Muhammad in the Bible =======================
D("deut-18", "Muhammad in the Bible", "Deuteronomy 18:18, 'a prophet like you from among their brothers', is Muhammad.",
  "'From among YOUR brothers' (18:15), and 'brothers' in Deuteronomy means fellow Israelites (17:15; 18:2: the Levites have no inheritance 'among their brothers', meaning the other tribes). The prophet like Moses knows God face to face and does signs and wonders (Deuteronomy 34:10-11). Peter says it's Jesus (Acts 3:22-26). Muhammad did no miracles by the Quran's own account (17:59, 17:90-93).",
  [("Ishmaelites are brothers of Israel.", "Then the king in 17:15, 'one from among your brothers, not a foreigner', could be an Ishmaelite. Nobody reads it that way.")],
  ["Deuteronomy 18:15", "Deuteronomy 18:18", "Deuteronomy 17:15", "Deuteronomy 18:2", "Deuteronomy 34:10", "Acts 3:22", "Quran 17:59"], "deuteronomy 18 prophet like moses")
D("paraclete", "Muhammad in the Bible", "The Paraclete in John 14-16 is Muhammad (Ahmad, Quran 61:6).",
  "Jesus says the Helper is the Holy Spirit (John 14:26), that he will be IN you and with you forever (14:16-17), that the world can't see him, and that he'll come within days (Acts 1:5). Muhammad came 600 years later, was seen by the world, and died. The Greek is parakletos in every manuscript, never periklytos.",
  [("Periklytos means Ahmad, praised one.", "No manuscript out of thousands has it. You'd have to change the text to get Muhammad.")],
  ["John 14:16", "John 14:17", "John 14:26", "John 16:7", "Acts 1:5", "Quran 61:6"], "paraclete comforter ahmad periklytos")
D("song-5-16", "Muhammad in the Bible", "Song of Songs 5:16 says 'Muhammadim' (altogether lovely).",
  "The Hebrew word is machamaddim, 'desirable / pleasant things'. The same root appears in 1 Kings 20:6, 'whatever is pleasant in your eyes', and Hosea 9:6, 'their pleasant things of silver'. Nobody reads Muhammad there. And in Song 5:16 it's a woman describing her lover.",
  [], ["Song of Solomon 5:16", "1 Kings 20:6", "Hosea 9:6"], "song of songs muhammadim")
D("isaiah-29", "Muhammad in the Bible", "Isaiah 29:12 ('I cannot read') is Muhammad's first revelation.",
  "Read the context: verses 9-13 are a judgment on Israel, whose people honour God with their lips while their hearts are far from him (29:13), which Jesus quotes about the Pharisees (Matthew 15:8). The sealed book is a picture of spiritual blindness, not a prophecy of Muhammad.",
  [], ["Isaiah 29:12", "Isaiah 29:13", "Matthew 15:8"], "isaiah 29 cannot read iqra")
D("matthew-21-43", "Muhammad in the Bible", "Matthew 21:43: the kingdom will be taken from the Jews and given to another nation (the Arabs).",
  "Verse 42 says who: 'the stone the builders rejected has become the cornerstone', which is Jesus. The 'nation producing its fruits' is his Church, Jews and Gentiles (1 Peter 2:9 calls it 'a holy nation').",
  [], ["Matthew 21:42", "Matthew 21:43", "1 Peter 2:9"], "matthew 21:43 kingdom another nation")

# ======================= DEFENCE: morality and Old Testament =======================
D("ot-violence", "Morality", "The Bible commands genocide (1 Samuel 15; Numbers 31).",
  "Those were specific judgments in one time and place, recorded as history, not commands for believers today. Jesus says 'love your enemies' (Matthew 5:44) and told Peter to put away his sword (Matthew 26:52). Nobody follows Joshua as the eternal model; Muslims follow Muhammad as the best example for all time (33:21), so his wars matter in a way Joshua's don't.",
  [("God commanded it, so the Bible's God is violent.", "Same God who waited 400 years for the Amorites' sin to be complete (Genesis 15:16). Judgment, not a standing order.")],
  ["1 Samuel 15:3", "Numbers 31:17", "Matthew 5:44", "Matthew 26:52", "Quran 33:21", "Genesis 15:16"], "genocide violence old testament")
D("ezekiel-dung", "Morality", "God told Ezekiel to bake bread with human dung (Ezekiel 4:12).",
  "As fuel for the fire, in a symbolic act: verse 13 says it shows how Israel will eat unclean bread in exile. Ezekiel objects and God lets him use cow dung instead (4:15), an ordinary fuel in the ancient world. Compare Bukhari 233, where Muhammad tells men to drink camel urine as medicine.",
  [], ["Ezekiel 4:12", "Ezekiel 4:13", "Ezekiel 4:15", "Bukhari 233"], "ezekiel dung bread")
D("lot-david", "Morality", "Your prophets sinned: Lot's daughters, David's adultery.",
  "The Bible records their sins honestly and shows the consequences (2 Samuel 12). That's why we need a Saviour: every prophet sinned except Jesus. Your own hadith says Satan touches every child at birth except Mary and her son (Bukhari 3431), and the Quran tells Muhammad to ask forgiveness for his sins (47:19; 48:2).",
  [("Prophets are sinless in Islam.", "Then why does 48:2 speak of Muhammad's past and future sins being forgiven?")],
  ["2 Samuel 12:13", "Bukhari 3431", "Quran 47:19", "Quran 48:2"], "lot david adultery prophets sin")
D("slavery-bible", "Morality", "The Bible allows slavery.",
  "The Law regulated an existing institution, and punished man-stealing with death (Exodus 21:16; 1 Timothy 1:10 lists slave traders with murderers). Paul tells Philemon to receive Onesimus 'no longer as a slave, but as a beloved brother' (Philemon 16). Islam's model, Muhammad, owned slaves and took captives, and the Quran allows sex with them (4:24, 23:6).",
  [("Leviticus 25:44.", "Regulated, and Deuteronomy 23:15 forbids returning an escaped slave, the opposite of the slave law of every nation around.")],
  ["Exodus 21:16", "1 Timothy 1:10", "Philemon 1:16", "Deuteronomy 23:15", "Quran 4:24", "Quran 23:6"], "slavery slaves")
D("law-abolished", "Morality", "Jesus said he came not to abolish the law (Matthew 5:17), but Christians eat pork and skip circumcision.",
  "'Fulfil', not abolish: the law's sacrifices and food laws pointed to him. Jesus himself 'declared all foods clean' (Mark 7:19). The apostles in Acts 15 decided Gentiles don't need circumcision. The moral law stays: love God and neighbour (Matthew 22:37-40).",
  [], ["Matthew 5:17", "Mark 7:19", "Acts 15:19", "Matthew 22:37"], "law pork circumcision abolish")
D("women-silent", "Morality", "The Bible oppresses women (1 Timothy 2:12).",
  "It's about teaching authority in the church, not women's worth. In Christ 'there is neither male nor female' (Galatians 3:28); husbands must love their wives 'as Christ loved the church and gave himself up for her' (Ephesians 5:25). Compare Quran 4:34, which allows striking wives, and Bukhari 304, which calls women deficient in intelligence.",
  [], ["1 Timothy 2:12", "Galatians 3:28", "Ephesians 5:25", "Quran 4:34", "Bukhari 304"], "women oppress")

# ======================= DEFENCE: misc =======================
D("jesus-muslim", "Other", "Jesus was a Muslim: he submitted to God, prostrated, and said 'Alaha'.",
  "By that logic Abraham and every Jew were Muslims too, and the word loses meaning. Jesus prostrating in Gethsemane (Matthew 26:39) is a man praying in agony, not the Muslim salah. A Muslim must believe Muhammad is God's messenger, and Jesus never mentioned him. And Jesus claimed to forgive sins, accepted worship and said 'no one comes to the Father except through me' (John 14:6). No Muslim may say that.",
  [], ["Matthew 26:39", "John 14:6"], "jesus was muslim submit prostrate")
D("idolatry-icons", "Other", "Orthodox Christians worship Mary, saints and icons, which is idolatry.",
  "We honour, we don't worship. The Seventh Council (787) separated worship (latreia), for God alone, from honour (proskynesis). God told Moses to make golden cherubim for the ark (Exodus 25:18). Asking the saints to pray for us is like asking a friend (James 5:16), and they're alive in God (Luke 20:38). Muslims kiss the Black Stone and circle the Kaaba (Bukhari 1597); is that idolatry?",
  [("Umar said he only kissed it because Muhammad did.", "Exactly: honouring an object because of who it points to is not worshipping it. Same for icons.")],
  ["Exodus 25:18", "James 5:16", "Luke 20:38", "Bukhari 1597"], "icons saints mary idolatry kaaba black stone")
D("same-god", "Other", "Allah is just the Arabic for God. Arab Christians say Allah.",
  "The word's fine. The question is who it describes. The God of the Bible has a Son (Psalm 2:7; John 3:16); the Quran says God has no son (112:3). 'Whoever denies the Son does not have the Father' (1 John 2:23). Same word, two different descriptions at the most important point.",
  [], ["Psalm 2:7", "John 3:16", "1 John 2:23", "Quran 112:3"], "allah same god arabic")
D("original-sin", "Other", "Original sin is unfair: why am I guilty for Adam?",
  "In Orthodox teaching we inherit Adam's mortality and fallen condition, not his personal guilt. That's why the world is broken and we all sin (Romans 3:23; 5:12). Even the Quran has Adam and his wife sent down from the garden (2:36), and Bukhari 3431 says Satan touches every child at birth except Mary and Jesus.",
  [], ["Romans 3:23", "Romans 5:12", "Quran 2:36", "Bukhari 3431"], "original sin adam unfair")

# ======================= ATTACK: questions to ask =======================
A("dilemma", "The Quran and the Bible", "Was the Gospel the Christians had in the 600s reliable or not?",
  "The Quran tells Christians to judge by the Injil they had (5:47), says they stand on nothing until they uphold it (5:68), and tells Muhammad to ask those who read it (10:94). That Gospel teaches the crucifixion and the Son. If it was reliable, Islam is wrong about Jesus. If it wasn't, the Quran told them to judge by a corrupted book.",
  [("It was corrupted.", "Then why does Allah tell them to judge by it, and say no one can change his words (6:115)? And we have it from centuries before Muhammad."),
   ("The Injil is a lost book.", "7:157 says it was WITH them. Show me one page.")],
  ["Quran 5:47", "Quran 5:68", "Quran 10:94", "Quran 6:115", "Quran 7:157"], "islamic dilemma injil reliable")
A("mutawaffika", "The Quran and the Bible", "Your Quran 3:55: Allah says to Jesus 'I will cause you to die and raise you to me'. Did Jesus die?",
  "Bukhari's Book of Tafsir quotes Ibn Abbas, the greatest early interpreter: mutawaffika means 'I will cause you to die' (a chapter note, not a numbered hadith). The same verb is used of death in 39:42. Die, then raised: our story, from your book. 19:33 has Jesus speak of the day he dies and the day he's raised.",
  [("He'll die after he returns.", "The verse says die, then raise. You've reversed the order to fit the theology.")],
  ["Quran 3:55", "Quran 19:33", "Quran 5:117", "Quran 39:42"], "3:55 die raise ibn abbas mutawaffika")
A("mary-trinity", "The Quran and the Bible", "Why does the Quran think Christians take Jesus and Mary as two gods (5:116)?",
  "No church has ever worshipped Mary as God. The Quran also condemns 'Allah is the third of three' (5:73), which no creed says. If God wrote it, why does it misdescribe the Trinity?",
  [("It's about honouring Mary too much.", "The verse says 'two gods besides Allah'. That's calling her a god, which Christians reject.")],
  ["Quran 5:116", "Quran 5:73", "Quran 4:171"], "mary trinity 5:116 third of three")
A("missing-verses", "Preservation", "Where are the verses of the ten sucklings and of stoning?",
  "Muslim 1452: Aisha says the verse was still recited as Quran when Muhammad died. Bukhari 6829: Umar says the verse of stoning was revealed and recited, and worries people will say they don't find it. Neither is in your Quran.",
  [("They were abrogated.", "Abrogated after he died? Revelation had stopped. Who removed them?")],
  ["Muslim 1452", "Bukhari 6829"], "missing verses stoning suckling preservation")
A("uthman-burned", "Preservation", "If the Quran was perfectly preserved, why did Uthman burn the other copies?",
  "Bukhari 4987: Uthman had his copy sent out and ordered all other Quranic material burned. Ibn Mas'ud, whom Muhammad named as a teacher of the Quran, objected. If there was only one text, there was nothing to burn.",
  [("It was only about dialects.", "Then why burn them instead of keeping them, and why did Ibn Mas'ud object?")],
  ["Bukhari 4987", "Bukhari 4999"], "uthman burned copies codex ibn masud")
A("bewitched", "Muhammad", "Was Muhammad bewitched?",
  "Bukhari 5765: magic was worked on him until he imagined doing things he hadn't done. But the Quran says it's the wrongdoers who claim 'you follow only a man bewitched' (17:47; 25:8). Bukhari agrees with the accusation the Quran calls a lie. Which is right?",
  [("It only affected worldly matters.", "How do you know? His mind was affected so he imagined things that didn't happen. Which parts can you trust?")],
  ["Bukhari 5765", "Quran 17:47", "Quran 25:8"], "bewitched magic sihr")
A("aorta", "Muhammad", "What does the Quran say happens to a false prophet, and how did Muhammad die?",
  "Quran 69:44-46: if he invented sayings, 'We would have cut his aorta'. Bukhari 4428: Muhammad said he felt 'my aorta being cut' from the poison he ate at Khaybar.",
  [("It's just a figure of speech.", "Then why did Muhammad describe his own death in the same words?")],
  ["Quran 69:46", "Bukhari 4428"], "aorta poison khaybar false prophet")
A("best-example", "Muhammad", "Is Muhammad the best example for all people, for all time (33:21)?",
  "Then everything he did is a model. That includes marrying Aisha at six and consummating at nine (Bukhari 5133), taking captives (Muslim 1456) and the killing at Banu Qurayza (Abu Dawud 4404). The Bible records sins; the Quran holds up its prophet as the model.",
  [("It was normal back then.", "So is Islam's morality 7th-century custom or God's eternal law?")],
  ["Quran 33:21", "Bukhari 5133", "Muslim 1456", "Abu Dawud 4404"], "best example 33:21")
A("captives", "Muhammad", "Where is the woman's consent in Quran 4:24?",
  "Muslim 1456: at Awtas, the companions held back from captive women whose husbands were alive, then 4:24 was revealed allowing 'those your right hands possess'. Muslim 1438: they asked about coitus interruptus with captives because they wanted ransom.",
  [("Slavery was regulated.", "The question is consent. Where is it?")],
  ["Quran 4:24", "Muslim 1456", "Muslim 1438", "Quran 23:6"], "captives slaves right hand possess consent awtas")
A("qurayza", "Muhammad", "How were the males of Banu Qurayza sorted for execution?",
  "Abu Dawud 4404, from a survivor: 'those who had begun to grow hair (pubes) were killed, and those who had not were not killed.'",
  [("They were traitors.", "Boys who had just reached puberty were traitors?")],
  ["Abu Dawud 4404"], "qurayza pubic hair execution")
A("apostasy", "Muhammad", "What does Islam say about leaving Islam?",
  "Bukhari 6922: 'Whoever changed his Islamic religion, then kill him.' Compare 2:256, 'no compulsion in religion'. Which one is followed?",
  [], ["Bukhari 6922", "Quran 2:256"], "apostasy leave islam kill")
A("aisha", "Muhammad", "How old was Aisha?",
  "Aisha herself: married at six, the marriage consummated at nine (Bukhari 5133; Muslim 1422 through several chains). She was taken from a swing (Bukhari 3894) and still played with dolls (Bukhari 6130).",
  [("She was older / mature.", "Then Bukhari and Muslim are wrong on their own narrator's words. And the Quran says sound judgment must be tested (4:6).")],
  ["Bukhari 5133", "Muslim 1422", "Bukhari 3894", "Bukhari 6130", "Quran 4:6"], "aisha age")
A("decree", "Theology", "Does Allah decree evil acts?",
  "Quran 37:96: 'Allah created you and what you do.' 4:78: 'all is from Allah'. In the hadith of Jibril, belief in the decree, its good and its bad, is part of faith (Muslim 8). So if God planning the cross makes him a tempter, what does that make Allah?",
  [], ["Quran 37:96", "Quran 4:78", "Muslim 8"], "decree qadar evil plan james 1:13")
A("deceiver", "Theology", "Is Allah 'the best of deceivers'?",
  "Quran 3:54 and 8:30: khayr al-makirin, usually translated 'best of planners' or 'best of schemers'. If he made someone look like Jesus (4:157), he deceived Mary and the disciples. Is the God of truth the best deceiver?",
  [("Makr means planning.", "Then why is the same word used of the people plotting against Jesus in the same verse?")],
  ["Quran 3:54", "Quran 8:30", "Quran 4:157"], "deceiver makr best planner")
A("muhammad-sins", "Theology", "Why does the Quran tell Muhammad to ask forgiveness for his sins?",
  "Quran 47:19 and 48:2: 'that Allah may forgive you your past and future sins'. Bukhari 3431: Satan touches every child at birth except Mary and her son. Who is the sinless one?",
  [], ["Quran 47:19", "Quran 48:2", "Bukhari 3431"], "sinless muhammad forgiveness jesus")
A("jesus-unique", "Theology", "Who in the Quran is called the Word of God and a Spirit from him, creates life, and comes back to judge?",
  "Jesus: 'his Word, cast into Mary, and a spirit from him' (4:171); he creates birds from clay and gives life by Allah's leave (3:49); he's the Messiah (3:45). No other prophet in the Quran gets these titles. Why is Jesus unique even in your book?",
  [], ["Quran 4:171", "Quran 3:49", "Quran 3:45"], "word of god spirit jesus unique")
A("assurance", "Theology", "Do you know if you'll go to heaven?",
  "Quran 46:9: Muhammad says 'I do not know what will be done with me or with you.' Jesus: 'I give them eternal life, and they will never perish' (John 10:28). 1 John 5:13: 'that you may KNOW that you have eternal life.'",
  [], ["Quran 46:9", "John 10:28", "1 John 5:13"], "assurance salvation heaven")
A("sun-spring", "The Quran and science", "Where does the sun set in Quran 18:86?",
  "Dhul-Qarnayn 'found it setting in a muddy spring'. Muslims say it's how it looked to him; ask why a book from God records an appearance without correcting it, and how Tabari and other early commentators read it.",
  [("It's what he saw.", "Then why does 18:90 have him reach the place where it rises, as a place you can travel to?")],
  ["Quran 18:86", "Quran 18:90"], "sun sets muddy spring")
A("semen-backbone", "The Quran and science", "Where does semen come from, according to Quran 86:6-7?",
  "'From between the backbone and the ribs.' That's not where it's produced.",
  [], ["Quran 86:6", "Quran 86:7"], "semen backbone ribs")
A("fly-urine", "The Quran and science", "Should you dip a fly in your drink, and drink camel urine as medicine?",
  "Bukhari 3320: if a fly falls in your drink, dip it all in, because one wing has disease and the other the cure. Bukhari 233: men told to drink camel urine and milk.",
  [], ["Bukhari 3320", "Bukhari 233"], "fly drink camel urine")
A("satan-nose", "The Quran and science", "Does Satan spend the night in your nose and urinate in your ear?",
  "Bukhari 3295: Satan stays in the nose overnight. Bukhari 1144: Satan urinated in the ears of a man who slept through prayer.",
  [], ["Bukhari 3295", "Bukhari 1144"], "satan nose urinate ear")
A("sister-aaron", "History", "Why is Mary called 'sister of Aaron' (19:28)?",
  "Aaron lived 1,400 years before Mary, and Miriam was Aaron's sister. Muslims answer with Muslim 2135 (people were named after prophets); ask why the Quran also calls her father Imran (66:12), the name of Aaron and Miriam's father.",
  [("It's a title, like 'daughter of Abraham'.", "Then why does the Quran give her Miriam's father's name too?")],
  ["Quran 19:28", "Quran 66:12", "Muslim 2135"], "sister of aaron mary miriam")
A("gabriel-garment", "History", "How did Mary conceive, according to the Quran and Ibn Kathir?",
  "Quran 66:12 and 21:91: 'We breathed into her private part (farjaha) of Our spirit.' Ibn Kathir on 19:22: Jibril blew into the opening of her garment and the breath descended into her private part. In Luke 1:35 the power of the Most High overshadowed her.",
  [], ["Quran 66:12", "Quran 21:91", "Quran 19:17", "Luke 1:35"], "mary conceive gabriel garment")
A("clay-birds", "History", "Where does the story of Jesus making clay birds come from?",
  "Quran 3:49 and 5:110 tell it. The same story is in the Infancy Gospel of Thomas, a 2nd-century story no church accepted as Scripture. Why does the Quran repeat an apocryphal legend and miss the Gospels' actual Jesus?",
  [], ["Quran 3:49", "Quran 5:110"], "clay birds infancy gospel thomas")
A("readings", "Preservation", "Is there one Quran, word for word, or several readings?",
  "The Quran is recited today in Hafs and Warsh, and other readings, with real word differences. Example: 2:132, Hafs wa-wassa, Warsh wa-awsa. Your own site shows 8 readings side by side.",
  [("They're all revealed.", "Then 'one Quran, not one letter different' isn't true.")],
  ["Quran 2:132"], "hafs warsh qiraat readings")
A("same-standard", "Method", "Will you apply the same standard to the Quran that you apply to the Bible?",
  "Ask this whenever they attack a Bible verse. If a hard text in the Bible proves it false, does a hard text in Bukhari prove Islam false? Most of their attacks fall apart when they must answer the same question about their own books.",
  [], [], "double standard method")

FULL = [("Bukhari ", "Sahih al-Bukhari "), ("Muslim ", "Sahih Muslim "), ("Abu Dawud ", "Sunan Abi Dawud "), ("Tirmidhi ", "Jami' at-Tirmidhi ")]
def full(r):
    for a, b in FULL:
        if r.startswith(a): return b + r[len(a):]
    return r
for e in DEF + ATT: e["refs"] = [full(r) for r in e["refs"]]
out = dict(version=1, intro="The debate arsenal: common objections with the reply, and questions to put to the other side. Every reference links to the text.", defence=DEF, attack=ATT)
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content", "arsenal.json")
json.dump(out, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(DEF), "defence,", len(ATT), "attack")
