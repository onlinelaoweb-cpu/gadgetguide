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
 "Best smartwatches under 3000", "Best smartwatches under 5000", "Best earbuds under 1500",
 "Best earbuds under 3000", "Is a 2000 rupee smartwatch worth buying?",
 "Earbuds with noise cancellation under 5000: do they work?", "Best earbuds for calls",
 "Best smartwatches for women under 5000",
]
