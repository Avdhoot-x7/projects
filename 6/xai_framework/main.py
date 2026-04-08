
import docx
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def add_page_border(section):
    """Adds a simple box page border using Word's XML elements."""
    sect_pr = section._sectPr
    pg_borders = OxmlElement('w:pgBorders')
    pg_borders.set(qn('w:offsetFrom'), 'page')
    for border_name in ['top', 'left', 'bottom', 'right']:
        border = OxmlElement(f'w:{border_name}')
        border.set(qn('w:val'), 'single')
        border.set(qn('w:sz'), '4')
        border.set(qn('w:space'), '24')
        border.set(qn('w:color'), 'auto')
        pg_borders.append(border)
    sect_pr.append(pg_borders)

def main():
    # 1. Initialize Document
    doc = Document()
    
    # 2. Set Default Font (Times New Roman, Size 12)
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(12)

    # Setup Header, Footer, and Page Border
    section = doc.sections[0]
    add_page_border(section)
    
    header = section.header
    header.paragraphs[0].text = "The Impact of Social Media on Youth Communication"
    header.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT
    
    footer = section.footer
    footer.paragraphs[0].text = "Professional Report - Social Media Impact on Youth"
    footer.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

    # 3. Expanded Data for the 25 Pages
    pages_data = [
        ("1) Introduction", [
            ("Meaning of social media", "Social media encompasses a broad spectrum of digital platforms and applications that enable users to create, share, and exchange content in virtual communities. Unlike traditional media, which is a one-way broadcast, social media thrives on interactive dialogue, user-generated content, and immediate feedback loops. It has fundamentally reshaped human interaction, transforming distant global networks into accessible local communities and breaking down traditional communication barriers."),
            ("Growth of social media in the digital age", "Over the past two decades, the digital age has witnessed an unprecedented, exponential growth in social media usage. Propelled by the widespread availability of high-speed internet and the affordability of smartphones, social platforms have transitioned from niche networking sites into global communication infrastructures used by billions daily. The continuous evolution of features like live broadcasting and augmented reality ensures that these platforms remain central to the digital economy and human connection."),
            ("Importance of communication among youth", "Communication is the cornerstone of psychological and social development during adolescence and young adulthood. For today's youth, interacting with peers is essential for identity formation, building emotional intelligence, and understanding diverse societal norms. Social media serves as their primary playground for this socialization, offering safe spaces to test ideas, find supportive niche communities, and forge lifelong friendships across continents."),
            ("Purpose of studying social media impact", "Understanding the impact of social media is imperative because it dictates the modern social fabric. By studying these effects, educators, parents, and policymakers can identify both the educational opportunities and the psychological risks, allowing them to formulate strategies that guide youth toward safe and productive digital habits. Exploring both the positive advancements and negative consequences is crucial for developing robust media literacy programs tailored for the future.")
        ]),
        ("2) What is Social Media?", [
            ("Definition of social media", "At its core, social media relies on Web 2.0 technology, a transition in internet history that moved from static web pages to dynamic, user-generated environments. It is defined by its ability to facilitate the creation of online networks where users can share ideas, personal messages, and multimedia instantly. Beyond personal messaging, it encompasses discussion forums, microblogging, and immersive virtual reality spaces designed to keep participants engaged continuously."),
            ("Examples such as Instagram, Facebook, WhatsApp, and TikTok", "The landscape is dominated by heavyweights: Instagram focuses on curated visual storytelling; Facebook acts as a comprehensive networking and community-building site; WhatsApp prioritizes encrypted, instant direct messaging; and TikTok drives global trends through highly engaging, short-form algorithm-driven videos. Each of these major applications serves a highly specialized function, catering to the diverse psychological needs of content consumption and active engagement."),
            ("How social media platforms work", "These platforms utilize highly sophisticated, machine-learning algorithms designed to analyze user behavior. Every click, like, and second spent watching a video helps the platform learn the user's preferences, allowing it to curate a highly personalized feed that maximizes user retention and engagement. Furthermore, these platforms monetize this engaged user attention through targeted advertisements, creating an intricate ecosystem where personal data functions as the primary economic currency."),
            ("Evolution of social networking", "The evolution began with basic bulletin board systems and desktop-based sites like MySpace. Today, social networking is a mobile-first experience featuring live video streaming, augmented reality (AR) filters, and seamless e-commerce integration, fundamentally shifting how society interacts. Looking toward the future, the integration of artificial intelligence and advanced spatial computing stands to further revolutionize digital connectivity, transforming simple screens into deeply immersive digital realities.")
        ]),
        ("3) Youth and Technology", [
            ("Increasing use of smartphones", "Smartphones are no longer just communication devices; they are pocket-sized personal computers that act as an extension of the self. This constant physical proximity to technology means that youth are perpetually 'plugged in,' altering their daily routines, sleep patterns, and social expectations. The tactile habit of reaching for one's phone has become an automatic reflex, blurring the boundaries between active technological engagement and passive distraction."),
            ("Internet accessibility among young people", "The democratization of the internet, fueled by global expansions of Wi-Fi networks and budget-friendly mobile data plans, has granted unprecedented accessibility. Young people, regardless of urban or rural demographics, now have instant access to the collective knowledge and social networks of the entire globe. As internet access increasingly becomes viewed as a fundamental human right, this widespread digital penetration continues to rapidly accelerate global communication trends."),
            ("Digital generation and changing communication habits", "Today's youth are referred to as 'digital natives' because they have never known a world without the internet. Consequently, their communication habits are drastically different from previous generations; they favor rapid text-based messaging over phone calls, rely heavily on visual cues like emojis, and expect instant responses. This instantaneous communication model has led to the development of unique digital etiquettes, reshaping formal language and creating deeply nuanced modern conversational norms.")
        ]),
        ("4) Types of Social Media Platforms", [
            ("Overview", "To truly understand how youth communicate, one must categorize the platforms they use, as the medium often dictates the message. Each category of social media is engineered for a specific type of social interaction, ranging from deeply personal to broadly public. From purely visual media networks designed for aesthetic curation to highly complex discussion boards focusing on anonymous intellectual debate, understanding these unique typologies is essential for analyzing modern digital dynamics comprehensively.")
        ]),
        ("5) How Youth Use Social Media for Communication", [
            ("Text messaging and chatting", "Texting serves as the primary backbone of digital youth communication. It allows for continuous, asynchronous conversations that users can pause and resume at their convenience. This grants young people precise control over the timing, tone, and content of their replies. This deliberate pacing helps youth to better regulate their emotional responses during complicated discussions and meticulously craft their intended messages with much less pressure than real-time conversations require."),
            ("Voice and video calls", "While traditional cellular phone calls have seen a sharp decline, Voice over Internet Protocol (VoIP) and video calling applications like FaceTime and WhatsApp are incredibly popular. Video calls allow youth to maintain strong, intimate interpersonal bonds by observing facial expressions and body language, even when physically separated. Such visual connections prove profoundly invaluable for establishing deep empathy and preserving vital mental wellness during times of forced physical isolation or long-distance transitions."),
            ("Sharing photos, videos, and stories", "Visual communication is paramount for the digital generation. The introduction of the 'Story' feature—multimedia content that automatically disappears after 24 hours—allows youth to share unfiltered, authentic daily moments without the pressure of maintaining a permanent, curated aesthetic on their main profile. This ephemeral content drastically lowers the psychological barrier to posting, actively encouraging more frequent, genuine sharing and significantly decreasing performance anxiety related to digital permanence."),
            ("Participating in online group discussions", "Digital group chats are the modern equivalent of hanging out at the local park or mall. Youth utilize these virtual spaces to coordinate real-world events, collaborate on academic assignments, or simply bond over shared niche interests, creating tight-knit online micro-communities. These powerful digital hubs act as essential social anchors, providing a consistently available support system where young individuals consistently feel validated, safely heard, and fundamentally understood by an aligned peer group.")
        ]),
        ("6) Positive Effects on Communication", [
            ("Overview", "Despite frequent criticisms, social media platforms have introduced massive positive enhancements to how society communicates, making interaction faster, broader, and more inclusive. These transformative technological tools have effectively dismantled immense geographic and socioeconomic barriers, thereby profoundly democratizing both access to critical, life-altering information and the foundational freedom of personal global expression.")
        ]),
        ("7) Social Media and Self-Expression", [
            ("Youth sharing opinions and creativity", "Social media provides youth with an unprecedented global stage. Young individuals can share their original music, digital artwork, creative writing, or political commentary with an audience of thousands or even millions. It democratizes the creative process, ensuring anyone with a smartphone can become a recognized creator. The instantaneous feedback loop of likes and supportive comments heavily incentivizes consistent artistic growth, nurturing latent talents that might have otherwise remained completely overlooked in traditional conservative environments."),
            ("Posting content such as photos, reels, and blogs", "Formats like Instagram Reels, TikTok videos, and personal blogs give youth a dynamic canvas to express their unique perspectives and talents. Curating a specific aesthetic or editing engaging video clips has become a modern art form, allowing youth to showcase their skills to a supportive global audience. Furthermore, successfully understanding how to utilize these digital tools effectively provides essential technical skills, ultimately laying strong, practical foundations for highly competitive future careers in digital marketing, journalism, and modern media production."),
            ("Development of personal identity online", "Adolescence is a critical period for identity formation. Social media allows youth to safely 'try on' different personas, discover what resonates with their internal sense of self, and find their authentic voice. It serves as a digital reflection of their ongoing internal growth and self-discovery journey. In these virtual environments, they can comfortably explore diverse subcultures and alternative lifestyles, continuously gaining newfound confidence to proudly embrace their true individualized selves in the real world.")
        ]),
        ("8) Social Media and Education", [
            ("Online learning groups", "Platforms like WhatsApp, Telegram, and Discord are heavily utilized by students to establish academic study groups. These digital environments allow students to ask questions, clarify complex concepts, and collaborate seamlessly on group projects well outside of traditional school hours. By fostering peer-to-peer digital learning, these dynamic spaces effectively reduce high academic anxiety and encourage active knowledge retention through collaborative mutual support paradigms."),
            ("Sharing study materials", "Social media has eliminated the friction of academic resource sharing. It is now incredibly easy to instantly distribute PDFs, lecture notes, and links to vital educational resources. If a student is absent, they can receive high-resolution photos of the whiteboard from a peer within seconds. This rapid, frictionless circulation of critical educational materials effectively ensures that no student is left functionally behind due to temporary illnesses or minor technological hindrances."),
            ("Educational pages and tutorials", "Platforms such as YouTube and Instagram host thousands of dedicated educational creators. These creators excel at breaking down complex academic subjects—ranging from advanced calculus to detailed historical documentaries—into easily digestible, highly engaging, and visually stimulating multimedia content. These free, globally accessible resources successfully act as a magnificent supplement to constrained traditional schooling, effectively accommodating wildly diverse visual and auditory learning styles simultaneously."),
            ("Communication between students and teachers", "Many progressive educators now utilize specialized communication platforms or closed social media groups to interact with their students. This allows teachers to send out instant assignment reminders, share motivational content, and foster a much more approachable, modernized dynamic in the educational experience. Breaking down these historical formal barriers encourages deeply meaningful mentor-student relationships, making educational environments feel significantly safer, far more supportive, and substantially more engaging for everyone.")
        ]),
        ("9) Negative Effects on Communication", [
            ("Overview", "While the benefits of digital connectivity are vast, the over-reliance on screen-mediated communication carries significant risks that can stunt the development of crucial interpersonal and real-world skills. The increasing lack of necessary in-person, nuanced interaction consistently leads to widespread, alarming phenomena, directly resulting in severe miscommunications, deeply entrenched emotional isolation, and the devastating erosion of fundamental human empathy.")
        ]),
        ("10) Cyberbullying and Online Harassment", [
            ("Bullying through social media platforms", "Cyberbullying remains one of the most destructive elements of social media. The veil of digital anonymity and physical distance emboldens bullies to engage in malicious behavior, saying cruel things online that they would likely never have the courage to say in a face-to-face confrontation. This troubling modern separation effectively strips away normal societal accountability, directly breeding incredibly toxic online environments heavily characterized by rampant hostility, unchecked aggression, and relentless intimidation tactics."),
            ("Negative comments, trolling, and harassment", "Public profiles leave young users highly vulnerable to trolling—the act of deliberately posting offensive or provocative content to elicit a reaction. Online harassment can rapidly escalate into coordinated group attacks, the spreading of vicious rumors, and the non-consensual sharing of embarrassing private media. These profoundly scarring digital attacks possess the frightening capacity to ruin completely innocent reputations in a matter of hours, permanently leaving deep emotional scars on developing youth."),
            ("Emotional impact on young users", "Unlike traditional playground bullying, which ends when a child returns to the safety of their home, cyberbullying is pervasive and inescapable. It follows the victim onto their personal devices 24/7, frequently leading to severe psychological distress, clinical depression, a drastic drop in academic performance, and tragic instances of self-harm. The feeling of being constantly monitored and relentlessly judged by an invisible digital audience creates a suffocating environment of profound anxiety and unyielding fear.")
        ]),
        ("11) Privacy and Security Issues", [
            ("Sharing personal information online", "Many young users fundamentally underestimate the permanence of the internet. They frequently overshare highly sensitive personal details—such as their home addresses, school locations, or real-time daily routines—inadvertently making themselves easy targets for digital predators, stalkers, or identity thieves. Once this sensitive data is publicly released into the digital ether, it becomes virtually impossible to permanently erase, leaving long-lasting vulnerabilities attached directly to their digital footprint."),
            ("Risk of hacking and data misuse", "A general lack of advanced cybersecurity knowledge, combined with the use of weak passwords and a susceptibility to sophisticated phishing scams, leaves young users highly vulnerable to hacking. Their private data, intimate photos, and personal messages can be easily stolen, misused, or sold on the dark web. Consequently, falling victim to such malicious digital breaches fundamentally violates a young person's core sense of safety, rapidly resulting in deep feelings of extreme violation and intense mistrust."),
            ("Importance of privacy awareness", "It is absolutely vital for youth to be thoroughly educated on digital privacy settings. Knowing how to lock down a public profile, restrict comment sections, disable location tracking, and identify suspicious malicious links are mandatory components of modern digital literacy and safety. Providing youth with this comprehensive technical knowledge acts as an essential, robust digital shield, ultimately empowering them to proactively protect their own valuable identities within increasingly hostile digital landscapes.")
        ]),
        ("12) Social Media Addiction", [
            ("Excessive use of social media platforms", "Social media applications are meticulously engineered by software developers and behavioral psychologists to be highly habit-forming. Features such as infinite scrolling, auto-playing videos, and unpredictable push notifications are designed specifically to trigger dopamine releases in the brain, fostering addictive behavioral loops. This fundamentally intentional structural design transforms casual digital browsing into an intense, compulsive necessity, effectively overriding a user's natural willpower and highly rational boundaries."),
            ("Distraction from studies and daily responsibilities", "The constant, demanding ping of social media notifications serves as a massive cognitive distraction. Youth frequently find themselves trapped in cycles of procrastination, spending hours scrolling through algorithmically curated feeds instead of completing academic assignments, participating in physical sports, or engaging with their families. This extreme digital interference drastically reduces deep focus spans, resulting in tragically diminished academic potential and the sad, unfortunate neglect of invaluable real-world talents."),
            ("Poor time management", "Immersion in social media heavily distorts a user's perception of time. What is intended to be a 'quick five-minute check' of an Instagram feed can easily devolve into hours of lost time. This chronic mismanagement of time negatively impacts sleep schedules, academic productivity, and overall physical health. Persistent, long-term sleep deprivation severely compromises adolescent brain development, leading to chronic daytime fatigue, emotional instability, and heavily diminished cognitive performance.")
        ]),
        ("13) Impact on Relationships", [
            ("Online friendships and virtual interactions", "Social media facilitates the creation of entirely virtual friendships with individuals across the globe. While these connections can be incredibly supportive and meaningful, they inherently lack the physical presence and shared real-world experiences required to build the deepest levels of trust and emotional intimacy. Without crucial physical interaction, vital non-verbal cues and genuine emotional resonances remain entirely lost, often preventing relationships from fully maturing beyond superficial digital acquaintanceships."),
            ("Decrease in personal interaction", "When youth do gather in physical spaces, the phenomenon of 'phubbing' (phone snubbing) is increasingly common. This occurs when individuals ignore the human beings sitting directly in front of them in favor of staring at their screens, severely degrading the quality and depth of real-world social bonding. This behavior communicates to present peers that they are fundamentally less important than digital notifications, sparking deep resentment and causing significant erosion in interpersonal friendships."),
            ("Changes in communication patterns", "Modern relationships are increasingly maintained through low-effort 'micro-interactions,' such as sending a quick meme, liking a post, or replying with a single emoji, rather than engaging in long, meaningful conversations. While this keeps people connected on a superficial surface level, it can lead to a pervasive sense of emotional distance and isolation. Consequently, when highly complex emotional support is genuinely required in times of real crisis, these brittle micro-interactions frequently prove entirely insufficient.")
        ]),
        ("14) Social Media and Cultural Influence", [
            ("Exposure to different cultures and lifestyles", "Social media acts as a borderless global window. A teenager sitting in a rural town can instantly observe the daily lifestyle of a peer in Tokyo or Brazil. This unprecedented global exposure actively fosters cross-cultural awareness, societal tolerance, and a much broader understanding of diverse human traditions. Witnessing authentic, unedited daily global experiences successfully effectively dismantles historic prejudiced stereotypes and deeply encourages widespread international empathy."),
            ("Influence on fashion, trends, and behaviour", "Platforms like TikTok and Instagram serve as the modern, definitive arbiters of global style. Micro-trends in clothing aesthetics, popular music, and even conversational slang spread across the world in a matter of days. Youth rapidly adapt their personal communication styles and outward appearances to align with what is currently trending online. However, this hyper-accelerated trend cycle frequently causes widespread unsustainable consumerism, creating immense financial pressures for youth completely desperate to keep up visually."),
            ("Spread of global ideas and culture", "Beyond superficial fashion trends, deeper cultural and societal ideologies are propagated globally through social media networks. Movements surrounding environmental activism, mental health awareness, and global social justice are driven by digital youth culture, fundamentally shaping the moral and ethical communication frameworks of the younger generation. The lightning-fast spread of ideological concepts effectively enables magnificent grassroots social movements to gain remarkable global momentum practically overnight.")
        ]),
        ("15) Social Media and Information Sharing", [
            ("Quick spread of news and information", "For the vast majority of young people today, social media has entirely replaced traditional television and print media as their primary news source. Breaking global news, emergency alerts, and cultural events travel significantly faster on platforms like X (Twitter), keeping youth constantly informed in real-time. This instantaneous information loop fundamentally ensures that global populations remain consistently aware of urgent, rapidly developing domestic and vast international socio-political crises."),
            ("Risk of fake news and misinformation", "The major detriment to this rapid, democratized sharing is the complete lack of traditional editorial oversight. Misinformation, highly convincing deepfakes, and sensationalized clickbait headlines spread like wildfire. Youth can easily be manipulated by false narratives if they lack the critical media literacy skills required to discern fact from fiction. This widespread rampant disinformation profoundly degrades general societal trust in highly respected institutions and frequently influences very dangerous real-world radical behaviors."),
            ("Importance of verifying information", "It has become a crucial responsibility for young digital communicators to learn the art of fact-checking. Understanding how to cross-reference sensational social media claims with reputable, established journalistic outlets before hitting the 'share' button is vital to stopping the spread of dangerous digital misinformation. Educators must strongly prioritize teaching advanced digital skepticism as a foundational pillar of modern, comprehensive education frameworks.")
        ]),
        ("16) Excessive Smartphone Usage", [
            ("Increasing number of people using smartphones for long hours", "Modern screen time reports frequently reveal alarming statistics, with many youths spending upward of 6 to 9 hours a day actively engaging with their devices. The smartphone has transitioned from a simple, utilitarian communication tool into a constant, unavoidable companion that dictates their daily lives. The continuous, unyielding glowing blue light emission profoundly disrupts natural circadian rhythms, directly leading to major, systemic physical health complications heavily rooted in chronic sleep loss."),
            ("Overdependence on mobile phones for communication", "Many young individuals experience genuine psychological distress when separated from their devices—a modern condition officially recognized as nomophobia (no-mobile-phone phobia). They rely on their digital screens so heavily that they struggle to navigate basic real-world social situations without the protective 'safety blanket' of their phone. This profound technological crutch fundamentally hinders their core ability to develop complex, necessary real-world conflict resolution strategies and basic conversational fluidity."),
            ("Reduction in real-world interaction", "Because digital interaction is heavily curated, easily edited, and requires significantly less emotional vulnerability, youth may actively choose to opt out of real-world socializing. Over time, this avoidance can lead to severe social isolation and a stark lack of development in practical, real-world interpersonal dynamics. Missing out on critical face-to-face engagements greatly delays essential psychological maturity and fundamental emotional preparedness strictly necessary for functional adult life.")
        ]),
        ("17) Impact of Social Media on Mental Health", [
            ("Anxiety and stress caused by online pressure", "The intense, unyielding pressure to maintain a flawless, successful online image creates immense psychological anxiety. Youth frequently obsess over digital metrics—such as the number of likes, comments, or views a post receives—dangerously equating these arbitrary digital numbers with their actual personal worth and societal standing. This relentless, unending quest for public digital validation leads directly to massive emotional exhaustion and highly prevalent, alarming rates of persistent clinical anxiety."),
            ("Comparison with others on social media", "Social media functions essentially as a curated highlight reel of life's best moments. Users purposefully edit, filter, and selectively post their successes. When youth constantly compare their own difficult behind-the-scenes reality to the artificial highlight reels of their peers and influencers, it creates heavily distorted, unrealistic standards of beauty, wealth, and happiness. Recognizing that this deeply curated version of reality is inherently false remains exceptionally difficult for developing, highly impressionable minds."),
            ("Feeling of loneliness or low self-esteem", "Ironically, despite being part of the most digitally 'connected' generation in human history, numerous psychological studies indicate record-high levels of profound loneliness among heavy social media users. The inherently superficial nature of online validation often leaves youth feeling intensely empty, inadequate, and struggling with chronic low self-esteem. Fostering deeply genuine physical connections away from digital screens is critical to combating an emerging global crisis of extreme youth isolation.")
        ]),
        ("18) Impact on Language and Communication Style", [
            ("Overview", "The necessity for speed and efficiency in digital messaging has fundamentally altered the rules of the English language, creating a unique digital dialect with its own vocabulary and grammar rules. While language naturally evolves dynamically over time, the exceedingly massive scale and rapid pace of this purely digital transformation raise significant questions regarding long-term, widespread literacy and future professional communication competencies.")
        ]),
        ("19) Social Media and Youth Identity", [
            ("Building online personalities", "Youth invest massive amounts of time and emotional energy into meticulously crafting their digital avatars. Every detail is calculated: the specific music attached to their profile, the color palette of their photos, and the social causes they publicly support all serve as deliberate puzzle pieces in building a specific public digital identity. These highly curated online personas act essentially as an exploratory digital sandbox, allowing experimentation yet often starkly conflicting with their genuine internal personalities."),
            ("Influence of friends and social media influencers", "Digital influencers act as the ultimate modern role models. Their highly visible communication styles, purchasing habits, and publicized lifestyles heavily dictate what youth consider to be 'cool' or socially acceptable. This immense parasocial influence can easily sway a young person's core values and personal identity. Youth constantly find themselves unknowingly adopting highly commercialized goals, mistakenly directly equating extreme material wealth and digital fame with essential true happiness."),
            ("Desire for online popularity and recognition", "The concept of 'going viral' is a deeply entrenched aspiration for many digital natives. The relentless pursuit of followers, views, and fleeting digital fame can sometimes pressure youth to completely compromise their authentic selves, acting in extreme or out-of-character ways solely designed to manipulate the algorithm and generate attention. This immense pressure effectively creates a fragile societal environment where sheer digital shock value is heavily prioritized over deep genuine substance.")
        ]),
        ("20) Impact on Children", [
            ("Early exposure to smartphones and social media", "Children are currently being introduced to smartphones and tablet computers at alarmingly young ages. Often, long before they can read fluently, they are expertly navigating YouTube algorithms and interacting with complex online multiplayer games, fundamentally shaping their baseline communication foundations from a toddler age. This extremely early screen reliance risks stunting very basic cognitive developments fundamentally associated with purely hands-on, highly creative real-world play."),
            ("Influence on learning habits and behaviour", "Constant, daily exposure to rapid-fire, highly stimulating digital content (such as 15-second looping videos) can severely artificially shorten a child's natural attention span. They grow up expecting immediate, high-dopamine gratification and often deeply struggle with slower, traditional, deep-focus learning methods like reading printed books. This severe shift ultimately forces modern educational institutions to drastically reconsider their core teaching methods to successfully hold deeply fractured attention spans."),
            ("Need for parental guidance", "Young children simply do not possess the required cognitive maturity to safely navigate the complex psychological landmines of the digital world alone. Active, vigilant parental involvement is absolutely required to enforce healthy screen time limits, strictly monitor content consumption, and explicitly teach the fundamental basics of polite, safe digital communication. Establishing these firm boundaries enormously mitigates serious risk factors, actively ensuring children use early technology for beneficial learning rather than addictive escapism.")
        ]),
        ("21) Impact on Teenagers and Youth", [
            ("Strong influence on communication style", "For the teenage demographic, social media strictly dictates the modern rules of social engagement. They must rapidly learn and adapt to the complex unwritten rules of digital etiquette—such as precisely how long to wait before replying to a message to not seem desperate, or the severe social implications of leaving a peer 'on read.' These subtle digital micro-interactions successfully carry immense social weight, frequently dictating entirely one's fundamental social hierarchy within vast high school environments."),
            ("Social pressure and need for online approval", "The teenage years are naturally plagued by intense biological and social peer pressure; social media amplifies this natural anxiety by a factor of thousands. The pervasive Fear Of Missing Out (FOMO) aggressively drives them to constantly monitor their digital feeds to ensure they remain included in the dominant social narratives of their peer group. This devastating anxiety creates heavily compulsive checking habits, severely impacting their overall cognitive well-being and persistent focus."),
            ("Influence on lifestyle and decision making", "From selecting which prestigious university to attend, to deciding what specific brands of clothing to purchase, digital networks play a massive role. Peer posts, viral product reviews, and paid influencer endorsements heavily guide and dictate the critical life and financial decisions of young adults transitioning into independence. They must proactively learn how to successfully separate deeply authentic advice from thinly veiled native advertising to make completely autonomous choices.")
        ]),
        ("22) Impact on Adults and Elderly", [
            ("Social media used to stay connected with family", "While academic focus is most often placed on the youth demographic, adults and the elderly increasingly rely on platforms like Facebook and WhatsApp to bridge physical and generational gaps. These platforms grant them the invaluable ability to instantly see photos of distant grandchildren and remain actively updated on vital family events. This robust, seamless connection profoundly reduces feelings of bitter isolation, drastically improving their overall psychological health and continuing social integration."),
            ("Learning new technologies for communication", "To communicate effectively and remain relevant in the lives of the younger generation, older adults are essentially forced to adapt to the digital age. They must undergo the often-frustrating process of learning how to navigate sensitive touchscreens, understand ever-changing digital slang, and operate complex video-calling software. This steep, intimidating technological learning curve actively demands profound patience, requiring communities to offer much stronger digital education resources specifically for older populations."),
            ("Challenges in understanding digital platforms", "The extraordinarily rapid, relentless pace of technological and algorithmic updates can be incredibly overwhelming for the elderly population. Furthermore, a lack of digital intuition makes them significantly more vulnerable to sophisticated digital financial scams and political misinformation, requiring immense patience and hands-on guidance from their younger, tech-savvy family members. Developing highly secure, remarkably intuitive user interfaces specifically aimed at elderly users remains a major, ongoing technological necessity.")
        ]),
        ("23) Role of Parents and Teachers", [
            ("Guiding responsible social media use", "Parents and educational professionals cannot simply rely on banning social media; prohibition is largely ineffective. Instead, they must act as active digital guides. This involves facilitating open, honest conversations about the harsh realities of digital permanence, the dangers of online strangers, and the proven psychological effects of excessive screen time. Only deeply empathetic, completely transparent discussions successfully build immense trust, ultimately allowing youth to freely disclose their major internet-related struggles."),
            ("Encouraging balanced communication habits", "Educators and parents should champion and actively enforce 'tech-free zones' within their domains, such as strictly banning phones at the family dinner table or during active classroom lectures. This forced disconnection is crucial to encourage traditional face-to-face communication and rebuild active, empathetic listening skills. These vital enforced pauses actively allow constantly overstimulated digital brains required time to fundamentally reset and deeply process complex daily emotions away from chaotic screens."),
            ("Monitoring online activities", "While respecting a young adult's growing need for privacy is important, responsible adults must prioritize fundamental safety. Utilizing robust parental control software appropriately, maintaining access to passwords for younger teens, and keeping a non-judgmental open dialogue about what youth are experiencing online helps prevent minor digital issues from escalating into life-altering cyberbullying events. An intentionally collaborative, highly communicative monitoring approach ensures optimal safety without constantly cultivating deep rebellious resentment.")
        ]),
        ("24) Government and Social Media Regulations", [
            ("Laws related to online safety", "Governments and legislative bodies worldwide are finally recognizing the urgent need to legally protect youth online. Strict data laws, such as the Children's Online Privacy Protection Act (COPPA) in the United States, severely restrict how digital corporations can collect and monetize data from minors, aiming to ensure a much safer digital environment. Continual, heavily accelerated legislative measures are drastically required to actively hold major digital mega-corporations fully accountable for severely harmful addictive practices."),
            ("Protection from cybercrime", "Specialized cyber police units and digital task forces are actively working around the clock to track down dangerous digital predators, malicious hackers, and perpetrators of extreme, life-threatening cases of cyberbullying. Global legislation is slowly but surely catching up to the speed of technology, making severe online harassment a strictly punishable criminal offense in many modern jurisdictions. This strong, ongoing governmental enforcement effectively deters major digital criminality and provides much deeper judicial recourse for severely traumatized victims."),
            ("Awareness programs about digital safety", "Government-sponsored and funded digital literacy programs are being aggressively rolled out in public school systems. These vital programs aim to explicitly teach youth how to identify sophisticated fake news, properly secure their personal digital accounts with two-factor authentication, and communicate respectfully, striving to make the internet a much more positive, productive space for the future generation. Continuous, massive financial investment into vastly expanding public cybersecurity education must effectively remain a primary top-tier societal priority.")
        ]),
        ("25) Conclusion", [
            ("Summary of positive and negative impacts", "Ultimately, social media acts as a profound double-edged sword for the modern youth. On one side of the blade, it offers unprecedented, democratized access to global information, borderless connectivity, and a powerful platform for creative self-expression. On the destructive side, it presents severe, documented risks to adolescent mental health, personal privacy, and the development of traditional, empathetic communication skills. Acknowledging this vast complexity is absolutely the crucial very first step toward systematically maximizing its immense benefits while deeply minimizing its tremendous harms."),
            ("Importance of responsible social media use", "The ultimate goal for society is not to entirely eradicate social media, as its integration into modern life is permanent. The goal is to teach the youth to master it. Responsible digital citizenship involves utilizing deep critical thinking, exercising profound empathy in digital text messaging, and developing the critical self-awareness required to know exactly when to turn the device off and step away. Consistently empowering youth to purposefully consume carefully selected, highly positive digital media directly shapes fundamentally healthier, more resilient online communities globally."),
            ("Need for balance between online and offline communication", "In conclusion, the healthiest approach to modern communication in the digital age is strict, intentional balance. Youth must be actively taught how to leverage the incredible, expansive power of digital platforms while simultaneously fiercely protecting the deep human empathy, vulnerability, and genuine connection that only traditional, face-to-face real-world interactions can provide. By effectively bridging this massive, widening gap, we successfully ensure that rapidly advancing technology ultimately consistently serves deeply authentic human connection rather than entirely replacing it.")
        ])
    ]

    # Iterate through data and build document
    for index, (title, content) in enumerate(pages_data):
        # Add Page Break (skip for the very first page)
        if index > 0:
            doc.add_page_break()
            
        # Add Title (Size 14, Centered, Bold)
        heading = doc.add_paragraph()
        heading.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = heading.add_run(title)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(14)
        run.bold = True
        heading.paragraph_format.space_after = Pt(18)

        # Image placeholders for specific pages
        if index in [1, 6, 11, 24]:
            img_para = doc.add_paragraph()
            img_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            img_run = img_para.add_run("[ INSERT RELEVANT WEB IMAGE HERE ]")
            img_run.font.color.rgb = RGBColor(128, 128, 128)
            img_para.paragraph_format.space_after = Pt(18)

        # Build Body Paragraphs
        for subtitle, text in content:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.line_spacing = 1.5
            p.paragraph_format.space_after = Pt(14)
            
            runner = p.add_run(f"{subtitle}: ")
            runner.bold = True
            p.add_run(text)

        # Add Tables to specific pages
        if index == 3: # Page 4: Types of Platforms
            table = doc.add_table(rows=1, cols=2)
            table.style = 'Table Grid'
            hdr_cells = table.rows[0].cells
            hdr_cells[0].text = 'Platform Category'
            hdr_cells[1].text = 'Primary Function for Youth'
            data = [
                ('Social Networking (Facebook, LinkedIn)', 'Building profiles, joining communities, and networking.'),
                ('Messaging (WhatsApp, Snapchat)', 'Fast, direct, and private text, voice, or photo chats.'),
                ('Video-Sharing (YouTube, TikTok)', 'Consuming and creating entertainment and trends.'),
                ('Microblogging (X, Threads)', 'Sharing brief thoughts and participating in global debates.')
            ]
            for category, function in data:
                row_cells = table.add_row().cells
                row_cells[0].text = category
                row_cells[1].text = function

        if index == 5: # Page 6: Positive Effects
            table = doc.add_table(rows=1, cols=2)
            table.style = 'Table Grid'
            hdr_cells = table.rows[0].cells
            hdr_cells[0].text = 'Positive Communication Effect'
            hdr_cells[1].text = 'Real-World Benefit'
            data = [
                ('Faster Communication', 'Instant global reach allows for immediate emergency updates.'),
                ('Easy Information Sharing', 'Crucial news and educational links can be broadcasted instantly.'),
                ('Maintaining Connections', 'Keeps extended families and long-distance friendships strong.'),
                ('Community Building', 'Youth can easily find niche support groups where they feel accepted.')
            ]
            for effect, desc in data:
                row_cells = table.add_row().cells
                row_cells[0].text = effect
                row_cells[1].text = desc

        if index == 8: # Page 9: Negative Effects
            table = doc.add_table(rows=1, cols=2)
            table.style = 'Table Grid'
            hdr_cells = table.rows[0].cells
            hdr_cells[0].text = 'Negative Communication Effect'
            hdr_cells[1].text = 'Impact on Youth Development'
            data = [
                ('Reduced Face-to-Face Skills', 'Youth struggle to read physical body language and maintain eye contact.'),
                ('Increased Misunderstandings', 'Text messages completely lack vocal tone, leading to rapid conflicts.'),
                ('Digital Over-Dependence', 'Stunts the development of deep conversational skills needed for careers.')
            ]
            for effect, desc in data:
                row_cells = table.add_row().cells
                row_cells[0].text = effect
                row_cells[1].text = desc

        if index == 17: # Page 18: Language Impact
            table = doc.add_table(rows=1, cols=2)
            table.style = 'Table Grid'
            hdr_cells = table.rows[0].cells
            hdr_cells[0].text = 'Linguistic Change'
            hdr_cells[1].text = 'Explanation & Academic Impact'
            data = [
                ('Short Forms & Acronyms', 'Terms like LOL or BRB save time but heavily bleed into formal academic writing.'),
                ('Heavy Reliance on Emojis', 'Visual symbols entirely replace complex words to convey tone and emotion.'),
                ('Informal Grammar', 'Deliberately skipping capital letters or punctuation to appear casual and unbothered.')
            ]
            for effect, desc in data:
                row_cells = table.add_row().cells
                row_cells[0].text = effect
                row_cells[1].text = desc

    # Save Document
    doc.save("Social_Media_Impact.docx")
    print("Success! The detailed 25-page 'Social_Media_Impact.docx' has been generated in your folder.")

if __name__ == "__main__":
    main()