# Content for the site. status: "live" pages are built; "draft" pages are listed in PLAN only.
SITE = {
    "name": "GadgetGuide India",   # placeholder name until the domain is chosen
    "tag": "Smartwatches and earbuds, explained before you buy",
    "email": "",                    # fill when decided
    "amazon_tag": "",               # fill with the new site's Associates tag
}

GUIDES = [
 {
  "slug": "how-to-choose-a-smartwatch",
  "title": "How to choose a smartwatch: the 7 specs that matter",
  "desc": "Display, battery, sensors, calling, app, build and fit: what to check on a budget smartwatch and what to ignore.",
  "intro": "Most budget smartwatch listings repeat the same big numbers. Only a few of them change how the watch feels after the first week. Check these seven, in this order.",
  "sections": [
   ("1. Display type and brightness", "AMOLED screens look sharper and show true black, which also saves battery on dark watch faces. LCD screens are cheaper and can look washed out outside. If you read the watch in sunlight, look for a stated peak brightness of 600 nits or more, and read user reviews for the phrase \"outdoors\"."),
   ("2. Battery life, read honestly", "A claimed \"10 days\" usually means the screen mostly off, no calling and no always-on display. Take the claim and halve it for normal use. Calling watches with a built-in speaker drain faster, so a 3 to 5 day result is common."),
   ("3. Bluetooth calling", "Calling means the watch has a speaker and microphone and pairs with your phone as a headset. It does not mean the watch has its own SIM. Check that the dial pad and contact sync are listed, because some watches only show call alerts."),
   ("4. Health sensors", "Heart rate and SpO2 readings on budget watches are good for trends, not for medical decisions. A watch that reads 5 to 10 beats away from a chest strap is normal at this price. Treat sleep and stress scores as rough guides."),
   ("5. Companion app", "The app decides whether you keep using the watch. Check that it is on both Android and iPhone, that it has recent updates, and that its Play Store reviews do not report frequent disconnects."),
   ("6. Build, strap and water rating", "IP67 means it survives splashes and rain, not swimming. A strap with a standard width can be swapped for a more comfortable one for a few hundred rupees."),
   ("7. Fit and weight", "A large 1.9 inch case looks good in photos but is heavy on a small wrist. Measure your wrist and compare it with the case size in the listing."),
  ],
  "faq": [
   ("Do cheap smartwatches work with iPhones?", "Most pair for notifications and basic tracking, but calling and some features can be limited on iPhone. Read the listing's compatibility line and the app's iOS reviews."),
   ("Is a smartwatch or a fitness band better?", "A band has longer battery and a lighter feel. A watch has a bigger screen and calling. See the comparison guide for the full decision."),
  ],
 },
 {
  "slug": "smartwatch-or-fitness-band",
  "title": "Smartwatch or fitness band: which should you buy?",
  "desc": "A simple way to decide between a smartwatch and a fitness band based on battery, screen, calling and comfort.",
  "intro": "Pick by how you will use it, not by price. The two products solve different problems.",
  "sections": [
   ("Choose a fitness band if", "You mainly want steps, sleep and heart rate. You want a week of battery. You wear it all day and at night, and a light weight matters more than a big screen."),
   ("Choose a smartwatch if", "You want to read messages on a larger screen, take calls from your wrist, or change watch faces. You are fine with charging every few days."),
   ("What both do equally well", "Step counts, basic heart rate and sleep trends are similar across both at the same price. Neither replaces a medical device."),
   ("A quick rule", "If you will not charge a device more than once a week, buy a band. If you will glance at your wrist for messages many times a day, buy a watch."),
  ],
  "faq": [
   ("Can a band show calls and messages?", "Most show alerts and let you reject a call. Taking the call from the band is rare."),
  ],
 },
 {
  "slug": "neckband-or-true-wireless-earbuds",
  "title": "Neckband or true wireless earbuds: which should you buy?",
  "desc": "How to choose between a Bluetooth neckband and true wireless earbuds for calls, gym, commute and battery.",
  "intro": "Neckbands win on battery and price. True wireless earbuds win on freedom and carry size. Here is how to choose.",
  "sections": [
   ("Neckband strengths", "Longer battery, usually 20 hours or more, and you rarely lose one. They are cheaper at the same sound quality and work well for long calls and commuting."),
   ("True wireless strengths", "No wire at all, a pocketable case that recharges the buds, and better for the gym or for wearing under a helmet or scarf."),
   ("For calls", "Look at the number of microphones and whether the listing mentions noise reduction for calls. Read reviews for the line \"people can hear me clearly\" before you trust the claim."),
   ("For gaming and video", "Latency matters. Look for a low latency mode in the listing, and read reviews that mention lip sync."),
   ("Our rule", "Daily commuter who takes many calls: neckband. Gym, walking and travel: true wireless."),
  ],
  "faq": [
   ("Are cheap true wireless earbuds safe to use for long calls?", "Battery is the limit. Check the stated talk time per charge and per case, and carry a short charging cable."),
  ],
 },
 {
  "slug": "how-to-spot-fake-reviews",
  "title": "How to spot fake reviews before buying electronics online",
  "desc": "Seven checks that help you judge whether the reviews on an electronics listing can be trusted.",
  "intro": "Review scores on electronics are easy to inflate. These checks take two minutes and catch most problems.",
  "sections": [
   ("1. Read the three star reviews first", "They are usually the most balanced. Look for specific complaints that repeat."),
   ("2. Sort by most recent", "A product with a good old score and bad recent reviews has probably changed in quality."),
   ("3. Look for specifics", "Honest reviews mention a detail, such as strap pain after a week or the app disconnecting. Generic praise repeated across reviews is a warning."),
   ("4. Check the dates", "Many five star reviews posted in a short window can mean a campaign."),
   ("5. Check photos and videos", "Real customer photos show the product in use. Studio images in reviews are a warning."),
   ("6. Compare with an independent review", "Search for a video review by a creator who bought the product and compare what they say with the listing."),
   ("7. Read the return policy", "A clear return window reduces the risk, whatever the reviews say."),
  ],
  "faq": [
   ("Can a site like this be trusted?", "We earn a commission if you buy through our links, which is disclosed on every page. We write the verdict ourselves and say who should not buy a product."),
  ],
 },
]

# Pages planned but not published until the owner provides real picks. Never published with invented data.
PLAN = [
 "Best smartwatches under 3000", "Best earbuds under 1500",
 "Best earbuds under 3000", "Is a 2000 rupee smartwatch worth buying?",
 "Earbuds with noise cancellation under 5000: do they work?", "Best earbuds for calls",
 "Best smartwatches for women under 5000",
]

GUIDES.append({
  "slug": "how-to-choose-a-power-bank",
  "title": "How to choose a power bank: capacity, speed and safety checks",
  "desc": "What mAh really means, how much charge you actually get, which fast charging label to look for, and the safety checks before you buy.",
  "intro": "Two power banks with the same big number on the box can feel very different in daily use. Check these seven things before you buy, in this order.",
  "sections": [
   ("1. Capacity: look at Wh, not only mAh", "mAh is only half the story, because it depends on voltage. Watt-hours (Wh) tell you the real energy. For example, Xiaomi's own spec sheet for its 4i lists a 10,000 mAh cell as 37 Wh at 3.7 V. If a listing gives only mAh, multiply by 3.7 and divide by 1000 to compare."),
   ("2. Expect less than the rated capacity", "Some energy is lost as heat while the power bank charges your phone, so what reaches the phone is noticeably lower than the number on the box. As a rough guide, a 10,000 mAh pack (about 37 Wh) tops up a typical phone about one to two times, depending on the phone's battery. Treat a 20,000 mAh pack as two to three or so charges, not four."),
   ("3. Charging speed and the label that matters", "Look for Power Delivery (PD) on a USB-C port. PD works with most new phones and many laptops. Quick Charge (QC) is common on USB-A ports. The number to read is the output of the single port you will use, such as 22.5 W. A fast power bank does nothing without a cable that can carry the same wattage."),
   ("4. What happens when you use two ports", "Many power banks split the output when two devices are plugged in. Digit's review of the Spigen ArcPack notes, for example, that multi-port output is capped at 15 W when charging more than one device. Check the listing for the number with all ports in use."),
   ("5. Safety marks and protection", "Buy only a power bank that lists safety protections such as overcharge, short-circuit and overheat protection, and that shows a BIS certification on the listing or the box. Stop using any pack that swells, gets very hot or has a damaged case."),
   ("6. Size, weight and ports", "A 10,000 mAh pack usually weighs around 200 to 280 g. A built-in cable is handy but is the part that most often fails, so a pack with a separate USB-C port is easier to repair. Match the ports to your devices."),
   ("7. Flying with a power bank in India", "Under DGCA rules, power banks go in your cabin bag, never in checked luggage, and must not be used or plugged into the seat socket during the flight. Up to 100 Wh is allowed without approval, which is roughly 27,000 mAh at 3.7 V. Between 100 and 160 Wh you need written approval from the airline, and above 160 Wh is banned. Air India allows at most two power banks per passenger. Keep the Wh or mAh rating readable on the case, since a faded label can get the pack confiscated. Check your own airline's page before you fly."),
  ],
  "faq": [
   ("Is 10,000 mAh or 20,000 mAh better?", "10,000 mAh is lighter and enough for one to two phone charges. 20,000 mAh suits trips, tablets and long days, but is heavier and slower to recharge."),
   ("Can I charge a laptop with a phone power bank?", "Only if it has a USB-C port with Power Delivery and enough watts for your laptop. Check the laptop charger's wattage and compare it with the power bank's output."),
   ("Why does my power bank charge my phone slowly?", "The most common causes are a cable that does not support fast charging, a phone that does not support the power bank's fast charging type, or using several ports at once."),
  ],
})

# Roundups: written from published reviews, not our own testing. No prices on the page.
ROUNDUPS = [
 {
  "slug": "best-smartwatches-under-5000",
  "title": "Best smartwatches under 5000 in India: a shortlist from published reviews",
  "desc": "Two smartwatches that keep coming up for budget buyers in India, what reviewers agree on, where they disagree, and who should skip each.",
  "intro": "We have not tested these watches ourselves. This page reads the published reviews and spec sheets for you and tells you where they agree and where they split. We list two watches rather than ten, because we only include a watch when we can point to real reviews of it.",
  "verdict": "Pick the Redmi Watch 5 Lite if you want the biggest screen and the longest claimed battery. Pick the CMF Watch Pro 2 if you want a smaller round watch with a cleaner design. If GPS accuracy for running matters most to you, read the warning under the CMF watch first.",
  "picks": [
   {
    "name": "Redmi Watch 5 Lite",
    "search": "Redmi Watch 5 Lite",
    "label": "Best for screen size and battery",
    "specs": [
      ("Display", "1.96 inch AMOLED, 410 by 502 pixels"),
      ("Battery claim", "Up to 18 days (maker's claim)"),
      ("GPS", "Built-in, five satellite systems"),
      ("Water rating", "5 ATM"),
      ("Calling", "Bluetooth calling with dual-microphone noise reduction"),
      ("Weight", "29.2 g without strap"),
    ],
    "spec_src": ("Xiaomi product page", "https://www.mi.com/np/product/redmi-watch-5-lite/"),
    "agree": "Reviewers describe a bright always-on AMOLED screen and an onboard GPS. One reviewer notes the watch is light at 29.2 g, which makes it comfortable to wear.",
    "agree_src": [("AndroidGuys review", "https://androidguys.com/reviews/redmi-watch-5-lite-review/"), ("CGMagazine review", "https://www.cgmagonline.com/review/hardware/redmi-watch-5-lite-smartwatch")],
    "split": "Independent hands-on testing of this exact model is thin. Many online listicles repeat the 18 day claim, but a buyer who used it for four months wrote that always-on mode gave 7 to 8 days with light to medium use. Expect a week, not 18 days, if you keep the always-on display on.",
    "split_src": [("Buyer review quoted on Desertcart", "https://www.desertcart.sg/products/659402981-watch-5-lite-1-96-amoled-advanced-in-built-gps")],
    "for": "Buyers who want a large screen, calling and GPS on a tight budget, and who are fine with a plain square design.",
    "skip": "Anyone who wants a round watch, or who needs proven GPS accuracy for serious running, since we found no accuracy test of this model.",
   },
   {
    "name": "CMF Watch Pro 2",
    "search": "CMF Watch Pro 2",
    "label": "Best for design",
    "specs": [
      ("Display", "1.32 inch AMOLED, 466 by 466 pixels, 620 nits peak"),
      ("Battery claim", "Up to 11 days (maker's claim)"),
      ("GPS", "Built-in, multi-system"),
      ("Water rating", "IP68"),
      ("Connectivity", "Bluetooth 5.3"),
    ],
    "spec_src": ("TechRadar review spec box", "https://www.techradar.com/health-fitness/smartwatches/cmf-watch-pro-2-review"),
    "agree": "TechRadar calls it a brilliant cheap smartwatch with a great design and plenty of features. GSMArena says running and cycling tracking was accurate enough and the software is clean. Business Standard says hands-free calling works well.",
    "agree_src": [("TechRadar", "https://www.techradar.com/health-fitness/smartwatches/cmf-watch-pro-2-review"), ("GSMArena", "https://m.gsmarena.com/nothing_cmf_watch_pro_2_review-amp-64888.php"), ("Business Standard", "https://business-standard.com/technology/tech-reviews/cmf-watch-pro-2-review-nothis-smartwatch-is-good-but-not-without-flaws-124100700597_1.html")],
    "split": "GPS is the clear disagreement. Android Authority lists the GPS as extremely unreliable, GSMArena lists a laggy GPS as a con, and FoneArena found it almost accurate against Strava on a phone. Business Standard also says step and sleep tracking can be inconsistent.",
    "split_src": [("Android Authority", "https://androidauthority.com/cmf-watch-pro-2-review-3473640"), ("FoneArena", "https://www.fonearena.com/blog/428117/cmf-watch-pro-2-review.html")],
    "for": "Buyers who care about how the watch looks, want a clean app, and use it mostly for notifications, calls and casual walks.",
    "skip": "Runners who need reliable GPS routes, and anyone who wants advanced health metrics. GSMArena notes it lacks ECG and skin temperature.",
   },
  ],
  "how": "We include a watch only when at least two published reviews of the same model exist and we can quote what they say. We link every source so you can read it yourself. We do not copy prices, because they change daily; use the button to see the current price on Amazon.",
 },
]

ROUNDUPS.append({
  "slug": "best-budget-anc-earbuds-india",
  "title": "Best budget earbuds with noise cancellation in India: a shortlist from published reviews",
  "desc": "Two budget true wireless earbuds with active noise cancellation, what reviewers agree on, where they disagree, and who should skip each.",
  "intro": "We have not tested these earbuds ourselves. This page reads published reviews and spec sheets and tells you where they agree and where they split. We list two pairs because we only include a pair when we can point to real reviews of it.",
  "verdict": "Pick the CMF Buds 2a if sound quality and ANC matter most and you do not make many calls. Pick the Realme Buds T310 if you want the strongest ANC claim and more microphones, and read the call quality warning first.",
  "picks": [
   {
    "name": "CMF Buds 2a",
    "search": "CMF Buds 2a",
    "label": "Best for sound",
    "specs": [
      ("Driver", "12.4 mm dynamic"),
      ("Noise cancellation", "Hybrid ANC, listed at 42 dB"),
      ("Microphones", "4"),
      ("Battery (Tom's Guide test)", "35.5 hours with ANC off, 23 hours with ANC on, case included"),
      ("Connection", "Dual device connection"),
    ],
    "spec_src": ("Tom's Guide review", "https://www.tomsguide.com/audio/earbuds/cmf-buds-2a-review"),
    "agree": "Tom's Guide calls them some of the finest budget earbuds, with audio that leans on Dirac tuning, customisable ANC and dual connection. Reviewers on the Nothing Community, a review programme run with the maker, also praise the sound and ANC for the price.",
    "agree_src": [("Tom's Guide", "https://www.tomsguide.com/audio/earbuds/cmf-buds-2a-review"), ("Nothing Community review", "https://nothing.community/d/37175/1")],
    "split": "Calls are the weak point. A community reviewer says people can hear you but the voice is a bit muddy. Both Tom's Guide and the community reviewers list the missing in-ear detection as a downside, and Tom's Guide adds that the buds feel plasticky. Note that the community reviewers received their units from the maker.",
    "split_src": [("Nothing Community call test", "https://nothing.community/d/38844-cmf-buds-2a-review-excellent-value-for-money"), ("Tom's Guide", "https://www.tomsguide.com/audio/earbuds/cmf-buds-2a-review")],
    "for": "People who mainly listen to music or podcasts, want effective ANC on a commute, and use two devices such as a phone and a laptop.",
    "skip": "Anyone who takes many calls in noisy places, or who wants the music to pause when a bud is removed.",
   },
   {
    "name": "Realme Buds T310",
    "search": "Realme Buds T310",
    "label": "Best for ANC claim and battery",
    "specs": [
      ("Driver", "12.4 mm dynamic bass driver"),
      ("Noise cancellation", "46 dB hybrid ANC with transparency mode"),
      ("Microphones", "Six in total, with AI call noise reduction"),
      ("Water and dust rating", "IP55"),
      ("Battery claim", "Up to 40 hours with the case (maker's claim)"),
    ],
    "spec_src": ("YugaTech spec sheet", "https://www.yugatech.com/spec/realme-buds-t310/"),
    "agree": "Gadget Pilipinas scored it 8.6 out of 10 after measuring it on a frequency response tester and found adjustable sound signatures through the Realme Link app. ZeeBiz describes comfortable, light buds with effective noise cancellation and the IP55 rating.",
    "agree_src": [("Gadget Pilipinas", "https://gadgetpilipinas.net/realme-buds-t310-review"), ("ZeeBiz", "https://zeebiz.com/technology/reviews/photo-gallery-realme-buds-t310-quick-review-a-competitively-priced-device-with-a-high-utility-factor-315191")],
    "split": "Reviewers disagree on calls and ANC strength. YugaTech says the microphones cancel outside noise as advertised, while AudioPick says ANC and calls may not be as strong as expected in real use. Treat the 46 dB figure as a lab number, not a promise.",
    "split_src": [("YugaTech", "https://yugatech.com/go/fzki"), ("AudioPick", "https://audiopick.in/reviews/realme-buds-t310-review/")],
    "for": "Buyers who want a long battery, a water-resistant rating and a large driver for bass, and who mostly use ANC for music.",
    "skip": "People whose main need is dependable call quality in noisy streets, since reviewers do not agree on it.",
   },
  ],
  "how": "We include a pair only when at least two published reviews of the same model exist and we can quote what they say. We link every source so you can read it yourself. Where a reviewer received the product from the maker, we say so. We do not copy prices, because they change daily; use the button to see the current price on Amazon.",
})

ROUNDUPS.append({
  "slug": "best-fitness-bands-india",
  "title": "Best fitness bands in India: a shortlist from published reviews",
  "desc": "Two fitness bands that keep coming up for first-time buyers in India, what reviewers agree on, where they disagree, and who should skip each.",
  "intro": "We have not tested these bands ourselves. This page reads published reviews and spec sheets and tells you where they agree and where they split. We list two bands rather than ten, because we only include a band when we can point to real reviews of it. A fitness band is lighter and cheaper than a smartwatch and lasts longer between charges; if you are unsure which you need, read our guide on smartwatch or fitness band first.",
  "verdict": "Pick the Xiaomi Smart Band 10 if you want the best-reviewed all-rounder with a bright screen and about two to three weeks of battery. Pick the Huawei Band 10 if you prefer the Huawei Health app and are happy with a week or so of battery. Neither has built-in GPS, so if you run without your phone, skip both.",
  "picks": [
   {
    "name": "Xiaomi Smart Band 10",
    "search": "Xiaomi Smart Band 10",
    "label": "Best all-rounder for first-time buyers",
    "specs": [
     ("Display", "1.72 inch AMOLED"),
     ("Battery claim", "Up to 21 days in typical use (maker's claim)"),
    ],
    "spec_src": ("Xiaomi product page", "https://www.mi.com/ph/product/xiaomi-smart-band-10/"),
    "agree": "Reviewers call it an accurate and comfortable tracker for the money. Tom's Guide says it tracks workouts accurately and is water-resistant for all types of training. Live Science calls it a superb budget fitness tracker. Gadgets and Wearables praises its heart-rate accuracy during exercise. TechRadar, Android Authority and Gadgets and Wearables all note that it has no built-in GPS and uses your phone for location.",
    "agree_src": [
     ("Tom's Guide review", "https://www.tomsguide.com/uk/wellness/fitness-trackers/xiaomi-smart-band-10-review"),
     ("Live Science review", "https://www.livescience.com/health/exercise/xiaomi-smart-band-10-fitness-tracker-review"),
     ("Gadgets and Wearables review", "https://gadgetsandwearables.com/2025/06/27/xiaomi-smart-band-10-review/"),
    ],
    "split": "Battery and heart-rate fit. Tom's Guide could not reach the advertised 21 days, while Live Science charged it only once in three weeks. Android Authority found that heart-rate accuracy can vary with fit, and that it seemed to falter with the magnetic strap, which fits less tightly.",
    "split_src": [
     ("Tom's Guide review", "https://www.tomsguide.com/uk/wellness/fitness-trackers/xiaomi-smart-band-10-review"),
     ("Live Science review", "https://www.livescience.com/health/exercise/xiaomi-smart-band-10-fitness-tracker-review"),
     ("Android Authority review", "https://www.androidauthority.com/xiaomi-mi-band-10-review-3571568"),
    ],
    "for": "First-time buyers who want a slim, cheap tracker with a bright screen, many workout modes and battery that lasts weeks.",
    "skip": "Runners who want to leave the phone at home, since there is no built-in GPS, and anyone who wants heart-rate variability data, which Gadgets and Wearables lists as missing.",
   },
   {
    "name": "Huawei Band 10",
    "search": "Huawei Band 10",
    "label": "Best for the Huawei Health app",
    "specs": [
     ("Display", "1.47 inch AMOLED"),
     ("Battery claim", "Up to 14 days (maker's claim)"),
     ("Water rating", "5 ATM"),
     ("Weight", "28 g"),
    ],
    "spec_src": ("Gadgetbyte review spec table", "https://gadgetbytenepal.com/huawei-band-10-review/"),
    "agree": "91mobiles says its battery should easily last over a week of moderate use, and ABS-CBN calls it a good fit for people just starting on fitness. The 5K Runner's spec sheet lists no onboard GPS, so route and distance tracking depend on a connected phone.",
    "agree_src": [
     ("91mobiles review", "https://www.91mobiles.com/hub/huawei-band-10-review/"),
     ("ABS-CBN review", "https://abs-cbn.com/news/technology/2025/2/24/review-huawei-band-10-is-a-good-fit-for-those-starting-on-fitness-0954"),
     ("The 5K Runner spec sheet", "https://the5krunner.com/specs/huawei/band-10/"),
    ],
    "split": "Battery and some health claims. 91mobiles expects roughly three days with the always-on display turned on, far below the 14 day claim, and notes the charger can easily come off. YugaTech repeats Huawei's claim of 97 percent nap detection accuracy and says it did not try the swim posture feature, so those claims are not independently checked.",
    "split_src": [
     ("91mobiles review", "https://www.91mobiles.com/hub/huawei-band-10-review/"),
     ("YugaTech review", "https://www.yugatech.com/gadget-reviews/huawei-band-10-review/"),
    ],
    "for": "Buyers who want a light, simple band, plan to use the Huawei Health app, and can live without always-on display.",
    "skip": "Anyone who needs built-in GPS, or who wants always-on display plus more than a few days of battery.",
   },
  ],
  "how": "We include a band only when at least two published reviews of the same model exist and we can quote what they say. We link every source so you can read it yourself. We do not copy prices, because they change daily; use the button to see the current price on Amazon.",
})

ROUNDUPS.append({
  "slug": "best-small-bluetooth-speakers-india",
  "title": "Best small Bluetooth speakers in India: a shortlist from published reviews",
  "desc": "Two pocket-size Bluetooth speakers that keep coming up for budget buyers, what reviewers agree on, where they disagree, and who should skip each.",
  "intro": "We have not tested these speakers ourselves. This page reads published reviews and tells you where they agree and where they split. Most of the reviews we found come from US and UK sites, so read them for how the speakers sound and last, and use the Amazon button to check the Indian listing and price. We list two speakers rather than ten, because we only include a speaker when we can point to real reviews of it.",
  "verdict": "Pick the Sony SRS-XB100 if you want the longer battery and the better sound in TechRadar's side-by-side test. Pick the JBL Go 4 if you want JBL's app and its ability to pair with other JBL speakers, and accept that several labs rate its sound poorly. Neither is loud enough for a party.",
  "picks": [
   {
    "name": "Sony SRS-XB100",
    "search": "Sony SRS-XB100 Bluetooth speaker",
    "label": "Best for battery and everyday sound",
    "specs": [
     ("Battery rating", "16 hours (maker's rating)"),
    ],
    "spec_src": ("Tom's Guide review", "https://www.tomsguide.com/reviews/sony-srs-xb100-bluetooth-speaker"),
    "agree": "Reviewers like its size and toughness. Tom's Guide says it packs a surprising punch for a low-cost speaker, and RTINGS notes an IP67 dust and water rating and the option to pair a second unit for stereo. In TechRadar's comparison of the Sony XB100 and the JBL Go 4, the Sony came out on top thanks to its sound quality.",
    "agree_src": [
     ("Tom's Guide review", "https://www.tomsguide.com/reviews/sony-srs-xb100-bluetooth-speaker"),
     ("RTINGS review", "https://rtings.com/speaker/reviews/sony/srs-xb100"),
     ("TechRadar review", "https://techradar.com/audio/hi-fi/wireless-bluetooth-speakers/sony-srs-xb100-review"),
    ],
    "split": "How good the sound is. TechRadar says the bass is effective but can overpower some tracks and the highs are lacking, and it wanted more EQ options. RTINGS says the sound is limited by the small design. Gadget Review adds that the sound shifts with how you place the speaker and that the volume is too low for outdoor gatherings.",
    "split_src": [
     ("TechRadar review", "https://techradar.com/audio/hi-fi/wireless-bluetooth-speakers/sony-srs-xb100-review"),
     ("RTINGS review", "https://rtings.com/speaker/reviews/sony/srs-xb100"),
     ("Gadget Review", "https://www.gadgetreview.com/sony-srs-xb100"),
    ],
    "for": "Buyers who want a small, tough speaker for a desk, a bag or the bathroom, with a battery that lasts a long day.",
    "skip": "Anyone who wants loud music for a room full of people, or who wants EQ controls.",
   },
   {
    "name": "JBL Go 4",
    "search": "JBL Go 4 Bluetooth speaker",
    "label": "Best for the JBL app and pairing",
    "specs": [
     ("Battery rating", "7 hours (stated)"),
    ],
    "spec_src": ("TechRadar review", "https://www.techradar.com/audio/wireless-bluetooth-speakers/jbl-go-4-review"),
    "agree": "Reviewers like how rugged and portable it is. What Hi-Fi? says it serves up a forward, cohesive sound in an affordable, rugged package. Tom's Guide found the sound stayed distortion free even with the volume turned up, and liked the free app, which has EQ settings and lets you link multiple speakers. TechRadar says that if you want a conveniently sized, reliably designed budget speaker, you will not be disappointed.",
    "agree_src": [
     ("What Hi-Fi? review", "https://www.whathifi.com/reviews/jbl-go-4"),
     ("Tom's Guide review", "https://www.tomsguide.com/audio/bluetooth-speakers/jbl-go-4-review"),
     ("TechRadar review", "https://www.techradar.com/audio/wireless-bluetooth-speakers/jbl-go-4-review"),
    ],
    "split": "Sound quality. TechGearLab calls it pretty poor, compressed and lacking clarity, and ranks it 12th of 15 speakers it tested. RTINGS says it is sub-par for listening to music. SoundGuys, whose review unit was supplied by JBL, says the Playtime Boost battery mode drastically decreases sound quality, and TechGearLab says the same mode makes it sound dull and compressed.",
    "split_src": [
     ("TechGearLab review", "https://www.techgearlab.com/reviews/audio/bluetooth-speaker/jbl-go-4"),
     ("RTINGS review", "https://www.rtings.com/speaker/reviews/jbl/go-4"),
     ("SoundGuys review", "https://www.soundguys.com/product/jbl-go-4/"),
    ],
    "for": "Buyers who want the app, EQ options and the ability to link it with other JBL speakers, and mostly play background music.",
    "skip": "Anyone who cares about sound quality or wants a battery that lasts more than an evening.",
   },
  ],
  "how": "We include a speaker only when at least two published reviews of the same model exist and we can quote what they say. We link every source so you can read it yourself, and we say when a reviewer got the unit from the maker. We do not copy prices, because they change daily; use the button to see the current price on Amazon.",
})
