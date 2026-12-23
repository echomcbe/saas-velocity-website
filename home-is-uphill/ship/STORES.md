# Getting Home Is Uphill into the stores

Prices and rules were looked up on 23 December 2026. Stores change them, so check the links before paying anything.

**If you are under 18, an adult has to do the steps marked "adult".** The accounts involve contracts, tax and bank details. Nobody has made an account, signed, sent in or paid for anything yet.

## The short version

1. **Make the free island really good.** Everybody plays it first, and it is what sells the others.
2. **Browser game sites first.** Sending the game in is free, and it is the quickest way to see if people like it. See section 0.
3. **Google Play** (Android). $25, once.
4. **Steam** (PC). $100 per game. $7.99 for the free island and the main island together.
5. **App Store** (iPhone and iPad). $99 every year for the account, not for each app. You need a Mac.
6. **Microsoft Store for Windows**, if you like. Free to join.
7. **Not Xbox for now.** See the end.

## The four islands

| Island | Phone and browser | Steam | Today |
|---|---|---|---|
| The free first island | Free | In the $7.99 | Not made yet |
| The main island (the mountain, Mum, Dad and Mina) | Paid once | In the $7.99 | Playable from start to finish |
| Third island | Paid once | Sold as an extra | Not made yet |
| Fourth island | Paid once | Sold as an extra | Not made yet |

Each island gets its own story, people and landscape. **An island goes on sale only when it can be walked from beginning to end.** Until the free island exists, the main island stays open for testing and nothing should be sent to a store.

## 0. Browser game sites

**Cost:** nothing. The game stays yours. They show the adverts and share the money.

- **CrazyGames.** The first launch is a trial and pays nothing. If it does well they ask for a full launch with their ad kit, and then pay every month once you have earned 100 euros. [Source](https://docs.crazygames.com/)
- **Poki.** They pick the games themselves and split the ad money in half. [Source](https://sdk.poki.com/)

A browser build has to start fast, so it needs to be much smaller than the full game. That build is not made yet. *Adult:* the account and the bank details.

## 1. Steam

**Cost:** $100 for each game, not refundable. Steam gives it back after the game has brought in $1,000. [Source](https://partner.steamgames.com/doc/gettingstarted/appfee)

**Steam's cut:** 30% is what the press reports. I could not find the number on a Valve page. The adult will see it in the contract. [Source](https://www.pcgamer.com/au/valves-new-revenue-sharing-favours-big-budget-games-and-indie-devs-arent-happy/)

**Steps**

1. *Adult:* sign up at [partner.steamgames.com/steamdirect](https://partner.steamgames.com/steamdirect) with their full legal name. The name on the bank account must match.
2. *Adult:* sign the two agreements, pay the $100, and fill in the bank, tax and identity forms. The tax check can take up to 30 days. [Source](https://partner.steamgames.com/doc/gettingstarted/onboarding)
3. Put up a "coming soon" page with the pictures in `ship/pictures/out/steam`. It must be up for at least two weeks. There is also a 21-day wait after paying. More time is better, because people can wishlist the game.
4. Fill in the content survey. **Say yes to the question about AI.** Steam asks about AI-made content that players see or hear, and this game was made with a lot of AI help. [Source](https://partner.steamgames.com/doc/gettingstarted/contentsurvey)
5. Upload the build. Reviews usually take one to five days.

I found no Valve page that gives a minimum age for selling. Treat it as an adult's job.

## 2. Google Play

**Cost:** $25, once. **You must be 18.** [Source](https://support.google.com/googleplay/android-developer/answer/6112435)

**Google's cut:** in the US, UK and Europe, 10% of the first $1 million a year plus 5% for using its payments. Elsewhere it is 15% of the first $1 million for now. [Source](https://support.google.com/googleplay/android-developer/answer/16954621)

**Read this first.** If a personal account sells anything, Google shows the owner's **full name and home address** to everybody on the store page. An organisation account shows the organisation's address instead, but it needs a registered organisation and a free D-U-N-S number. Decide this as a family before signing up. [Source](https://support.google.com/googleplay/android-developer/answer/13628312)

**Steps**

1. *Adult:* open the account, show ID, and prove they have an Android phone.
2. *Adult:* choose the app's inner name (see "Before the first upload").
3. Find **twelve people** with Android phones. They must join a closed test and stay in it for 14 days in a row. Then ask Google for permission to publish. That answer usually takes a week or less. [Source](https://support.google.com/googleplay/android-developer/answer/14151465)
4. In Play Console, make the products from the table under "What to charge", with exactly those names, and set their prices. The shop in the game appears by itself once they exist.
5. Fill in the forms about age, privacy and content. If you say the game is for children, the stricter Families rules apply.

## 3. App Store

**Cost:** $99 every year. [Source](https://developer.apple.com/programs/enroll/)

**Age:** the owner must be an adult where they live. Apple says a parent can enrol and share the account with a younger maker. The adult's legal name is shown as the seller.

**Apple's cut:** 15% if the adult joins the [Small Business Program](https://developer.apple.com/app-store/small-business-program/). It is free, but you have to apply. Without it the usual cut is about 30%.

**Steps**

1. *Adult:* enrol, then sign the Paid Apps agreement and fill in bank and tax.
2. On a **Mac with Xcode**, make the project (see "Making the builds"), open it and press Run with an iPhone plugged in. This has never been run on a Mac or an iPhone. Expect a few things to fix.
3. In App Store Connect, make the products from the table under "What to charge", with exactly those names.
4. Send it in for review.

**The risk:** Apple turns away apps that are only "a repackaged website" (rule 4.2). In our favour, the game works with no internet, has its own controls and is a whole game. They may still say no the first time. [Source](https://developer.apple.com/app-store/review/guidelines/)

## 4. Microsoft Store (Windows)

Free to join. Microsoft keeps 12% of game sales. A personal account is for people who are not selling as a business, so the adult should read that part before charging. [Source](https://learn.microsoft.com/en-us/windows/apps/publish/partner-center/open-a-developer-account), [source](https://learn.microsoft.com/en-us/windows/apps/publish/publish-your-app/why-distribute-through-store). Our Windows build would need one more kind of package for this store. That is not made yet.

## 5. Xbox: not now

To sell on Xbox you join ID@Xbox. You must be 18, or a parent starts it. [Source](https://developer.microsoft.com/en-us/games/publish/) The bigger problem is that this game is made with web technology. I found no supported way to run that as an Xbox game. It would mean rebuilding it in another engine, such as Unity, Unreal or Godot. If the PC version does well, that is the time to ask. A controller already works on PC.

## What to charge

**PC: $7.99 for the free island and the main island together.** No adverts and no warm stones for sale on PC: you get a few for free on the way.

| Game on Steam | Usual price |
|---|---|
| A Short Hike | $7.99 |
| Journey | $14.99 |
| Alba | $16.99 |
| Lonely Mountains: Downhill | $19.99 |
| Jusant | $24.99 |
| Cairn | $29.99 |

These are US prices from Steam on 23 December 2026. All of them were on sale that day for less.

A Short Hike is the closest: one small island, one climb, a warm story. The dearer games are longer or come from bigger teams. If the game is still short at launch, go lower. Raising the price when an island is added is fair. A second price tag for clothes on day one is not, so put the three outfits in the paid game, or sell them later as a small extra.

**Phone: free to start.** The whole first island is free, and the main island is bought once. The prices below are suggestions. You set the real ones in the store.

| Product name in the store | Kind | What it is | Suggested price |
|---|---|---|---|
| `supporter_pack` | bought once | Three outfits. Only looks: each piece is exactly as warm as the warmest one you have found yourself | $3.99 |
| `warm_stones_5` | used up | Five warm stones. Each one gets you up right where you fell, and keeps the worst of the cold off until the next fire | $0.99 |
| `warm_stones_20` | used up | Twenty warm stones | $2.99 |
| `harbour_parcel` | used up | Leather, meat, berries, arrows, cartridges and firewood. Once for each journey | $1.99 |
| `tip_tea` | used up | A thank-you. It unlocks nothing | $1.99 |
| The main island, and later each new one | bought once | Not in the shop yet. It comes when the free island is ready | $4.99 |

Every new fire also gives you a free warm stone, and waking up at the last fire is always free. So nobody ever has to pay to finish the game.

What is left from one sale, before tax: about $5.59 of $7.99 on Steam (at 30%), and about $3.39 of $3.99 on a phone (at 15%). Nobody can say how many people will buy it. It could be very few, so don't spend money you need.

**Things the shop will never do:** loot boxes, countdowns, making the game harder on purpose so that you pay, or selling something that isn't there yet. Those can bring in quick money. They also bring refunds, bad reviews and, with children playing, real trouble. A grown-up has to answer a sum before the first payment each time the game is started.

## What I could not check

- Whether Valve has its own age rule for sellers.
- The exact cut on Steam, and Apple's usual 30%. Both come from the press, not from a page of theirs.
- Whether a web game could ever run on Xbox. I found nobody saying it can, which is not the same as a no.
- What a reviewer at Apple or Google will say about this game.

## What is ready

| Thing | State |
|---|---|
| Linux app | Built and played here as far as the first walk |
| Windows app | The folder builds. Never run on a Windows computer yet |
| Mac app | Set up, but it must be built on a Mac |
| Android app | A test version builds. Never run on a phone |
| iPhone app | The project is made. Never built, needs a Mac |
| Shop | Works with a pretend store. Never tried with a real one |
| Icons and store pictures | Made from the game. Make them again when the game changes |

## Before the first upload

- **Choose the inner name.** It now says `com.example.homeisuphill`, which stores refuse. Pick something like `com.yourname.homeisuphill` in `ship/mobile/capacitor.config.json` and `ship/electron/package.json`. It can never change after the first upload.
- **Android signing key.** The adult makes it in Android Studio. Keep a copy somewhere safe and never put it in the project.
- **Android Studio** asks you to accept Google's licence. Read it and accept it yourselves.
- **Privacy page.** Phone stores want a web page about privacy. Ours can be short: the game collects nothing and saves only on the device.
- **Keep the credits.** Some clothes and the walking movement are free to use only if the makers are named. They are in the camp book under "Thanks to".
- **Check the name.** Search the stores and a trademark database for "Home Is Uphill" before you pay for anything.

## Making the builds

You need [Node](https://nodejs.org) 24 or newer.

```
cd ship/electron && npm install && npx install-electron
npm start          play it as an app
npm run pack       the folder to upload to Steam, in ship/out (run it on Windows for Windows)

cd ship/mobile && npm install
npm run android    makes the Android project, then open ship/mobile/android in Android Studio
npm run ios        makes the iPhone project (open it on a Mac)

node ship/pictures/shoot.mjs      all icons and store pictures again
```

**For Steam only:** put the game's number and the outfit pack's number in `ship/electron/steam.json` and run `npm install steamworks.js` in `ship/electron`. For Steam Cloud, the save file is `saves/home-is-uphill.json` in the app's own folder ("Home Is Uphill" in AppData, Application Support or .config).
