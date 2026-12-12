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
