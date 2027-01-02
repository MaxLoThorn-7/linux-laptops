# Plain-Python static generator. Edit DATA, run `python3 build.py`.
import html, json, os
U="unknown"
DATA=[
 dict(slug="lenovo-x9-15p",name="Lenovo X9-15p",distro="Omarchy",overall="Works (minor fix)",
  wifi=U,suspend=U,camera="Needed fix",audio=U,display=U,battery=U,
  summary="One owner reports Omarchy works out of the box except the camera, which they fixed quickly.",
  reports=[("Antonio Cangiano on X, 2026-10-16","https://x.com/acangiano/status/2111320896468406312",
   "\u201cThe Lenovo X9-15p is likely the nicest laptop I've ever had. Omarchy works out of the box, except for the camera, which the agent fixed in two minutes.\u201d")]),
 dict(slug="framework-13-amd",name="Framework Laptop 13 (AMD)",distro="Omarchy",overall="Works",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery="Owner reports ~6h (Ryzen 5 7640U, older battery)",
  summary="Two owners report it works well. One says only personal-preference configuration was needed; another, on a Ryzen 5 7640U model with an older battery, reports about six hours of battery life on Omarchy.",
  reports=[("r/omarchy comment, 2026-02-06","https://www.reddit.com/r/omarchy/comments/1qxj4fo/linux_laptop_omarchy_suggestions/",
   "\u201cI have a framework 13 amd and it works great, only configuration I needed was personal preference. everything else worked out of the box.\u201d"),
   ("Cynthia Toporowski (@ItsCynnamoroll) on X, 2026-10-24","https://x.com/ItsCynnamoroll/status/2113832857722642495",
   "\u201cI don't know what I was expecting when I installed @omarchy earlier today\u2026 Nope. No BS. Framework 13 7640u old battery, 6h battery life\u201d (excerpt)")]),
 dict(slug="dell-xps-14-panther-lake",name="Dell XPS 14 (Panther Lake)",distro="Omarchy 3.6",overall="Mixed (crash reports)",
  wifi=U,suspend=U,camera=U,audio=U,display="Works (incl. Studio Display, per post title)",battery="Owner says good",
  summary="Several owners say Omarchy runs well on the new XPS 14: one installed it right out of the box, one ran World of Warcraft at 60 fps on medium settings, and one says fan noise is his only gripe. But one owner of a days-old XPS 14 reports two crashes in one morning and points to a Dell community thread about abrupt crashes and shutdowns on battery on the 2026 XPS 14 and 16. He doesn't say which Linux distro he runs (his earlier post mentions Ubuntu), and no fix has been reported here yet. Worth watching before you buy.",
  reports=[("r/omarchy post","https://www.reddit.com/r/omarchy/comments/1sy0svs/dell_xps_14_panther_lake_studio_display_omarchy_36/",
   "Post titled \u201cDell XPS 14 Panther Lake + Studio Display + Omarchy 3.6\u201d: \u201cimmediately installed Omarchy 3.6 out of the box\u2026 a powerhouse in terms of battery and performance\u2026 seems to be working perfectly for what I\u2019ve thrown at [it]\u201d (excerpt as returned by search; partially truncated)."),
   ("Neil Chudleigh (@neilsuperduper) on X, 2026-11-08","https://x.com/neilsuperduper/status/2119565482902638794",
   "\u201cWoW Forever runs great on omarchy\u2026 this machine is pretty basic (dell xps 14)\u2026 worked out of the box got 60 fps with the new graphics on medium\u201d (excerpt; he also posted an unboxing-and-install video on 2026-11-04)"),
   ("Omar (@omarmsimon) on X, 2026-11-04","https://x.com/omarmsimon/status/2118120687940587708",
   "\u201cJumped from a lifetime Mac user to an XPS 14 on omarchy. Still can\u2019t get used to the fan noise\u2026.only gripe. Otherwise no looking back to MacOS\u201d"),
   ("Mark Maunder (@mmaunder) on X, 2026-11-09","https://x.com/mmaunder/status/2119798344990286051",
   "\u201cSecond crash this morning for me on a brand new XPS 14 only days old. Here\u2019s an Omarchy Linux thread reporting the same thing.\u201d (distro not stated in this post; his quoted post says \u201cRandom shutdown under ubuntu Linux\u201d)"),
   ("Dell Community thread (linked by @mmaunder)","https://www.dell.com/community/en/conversations/xps/xps-1416-2026-abrupt-crashshutdown-while-on-battery-da14260-da16260/6a41380230ba7b5c1c724a29?page=1",
   "Thread titled \u201cXPS 14/16 2026 abrupt crash/shutdown while on battery (DA14260, DA16260)\u201d; @mmaunder describes it as having six pages of reports. Not read in full here.")]),
 dict(slug="lenovo-thinkpad-t450",name="Lenovo ThinkPad T450",distro="Omarchy",overall="Works",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="One tester reports everything works out of the box.",
  reports=[("r/omarchy comment by u/porfiriopaiz, 2025-10-14","https://www.reddit.com/r/omarchy/comments/1o66zj1/hardware_suggestions_for_omarchy/",
   "\u201cJust tested it on Lenovo ThinkPad T450, everything works out of the box.\u201d")]),
 dict(slug="surface-laptop-7-snapdragon",name="Microsoft Surface Laptop 7 13.8\" (Snapdragon X Plus)",distro="Omarchy aarch64 (Dragon, in development)",overall="Experimental",
  wifi=U,suspend=U,camera="Face unlock (IR) works",audio=U,display=U,battery=U,
  summary="A developer is bringing up an Omarchy ARM build; face unlock via the IR camera is reported working. Everything else is unreported.",
  reports=[("Chris McLaughlin on X, 2026-10-09","https://x.com/qBitnaut/status/2108350982627233807",
   "\u201cI've been working on getting an Omarchy aarch64 Dragon build up on the Surface Laptop 7 (13.8\", Snapdragon X Plus X1P-64-100). What works - Face unlock (lock screen + sudo) with the built-in IR camera and emitter\u2026\u201d"),
   ("Omarchy Dragon announcement (context), DHH on X","https://x.com/dhh/status/2100833589042491769",
   "\u201cOmarchy Dragon is our new official team for working on making Omarchy run beautifully on @Qualcomm Snapdragon computers\u201d")]),
 dict(slug="macbook-pro-2015",name="Apple MacBook Pro (2015, Intel)",distro="Omarchy",overall="Works",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="Two owners on X say Omarchy runs well on a 2015 Intel MacBook Pro. Neither says which components they checked, so every item below is still unknown. One report is the 13-inch model; the other doesn't say the screen size.",
  reports=[("Marian Gabriel (@vladmariang) on X, 2026-10-08","https://x.com/vladmariang/status/2108285563728240957",
   "\u201cAlso on Macbook Pro 13\" 2015 works like I bought the laptop yesterday.....\u201d (reply to DHH; same post also says Omarchy installed straight away on an HP Omen, model not specified)"),
   ("Bj\u00f6rn (@teddybear_lost) on X, 2026-10-07","https://x.com/teddybear_lost/status/2107891169464074290",
   "\u201cI installed omarchy on my MacBook Pro from 2015 and it works great \U0001f642\U0001f44d\u201d (screen size not stated)")]),
 dict(slug="asus-rog-strix-g15-g512lv",name="ASUS ROG Strix G15 (G512LV)",distro="Omarchy",overall="Works (minor fix)",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="One owner installed Omarchy on this older ASUS gaming laptop in about seven minutes and says everything worked smoothly. The only issue they mention was loud fans, which they quieted by switching the power profile to quiet. They don't say which components they checked, so each item below is still unknown, including how the discrete NVIDIA GPU behaves.",
  reports=[("Aurelien Navarre (@anavarre) on X, 2026-10-16","https://x.com/anavarre/status/2111194211601272999",
   "\u201cInstalled Omarchy on an old ASUS ROG Strix G15 (G512LV) gaming laptop tonight. Took 7 minutes. Fan got a little crazy, which I fixed with: powerprofilesctl set quiet. Apart from that everything worked smoothly \U0001f44c\u201d")]),
 dict(slug="lenovo-thinkpad-t14s-gen-3",name="Lenovo ThinkPad T14s Gen 3",distro="Omarchy",overall="Works",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="One owner on X says Omarchy runs very fast on a ThinkPad T14s Gen 3, and notes the laptop can be bought used for a couple of hundred pounds. They don't say whether theirs is the Intel or AMD version, or which components they checked, so every item below is still unknown.",
  reports=[("Frank Cheung (@fcuk112) on X, 2026-10-20","https://x.com/fcuk112/status/2112690323398791443",
   "\u201c@omarchy is a joy to play around with - i got it running on a thinkpad T14s gen 3 (which can be had for a couple of hundred \u00a3) and it absolutely flies!\u201d (excerpt; post continues)")]),
 dict(slug="lenovo-thinkpad-t14-gen-2-intel",name="Lenovo ThinkPad T14 Gen 2 (Intel)",distro="Omarchy",overall="Works",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="One owner on X says Omarchy made their Intel ThinkPad T14 Gen 2 a \u201cdream laptop\u201d and calls these machines great little workhorses. Their only complaint is that the screen is hard to see in bright outdoor light, which is about the panel itself rather than Linux support. They don't say which components they checked, so every item below is still unknown.",
  reports=[("Nick (@maietta) on X, 2026-10-24","https://x.com/maietta/status/2114089169165455740",
   "\u201cI'm running a Second Gen Intel version of the T14. Omarchy made this a dream laptop. The only thing I wish now is ability to see the screen when it's bright out. Other than that these are great little workhorses.\u201d")]),
 dict(slug="asus-expertbook-b9",name="ASUS ExpertBook B9 (generation not stated)",distro="Omarchy",overall="Works",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="One owner on X says their ASUS B9, a laptop they had written off and handed to their kids, is still good to use once it runs Omarchy. They call it \u201cAsus B9\u201d without naming the generation (the B9 line is sold as the ExpertBook B9), and they don't say which components they checked, so every item below is still unknown.",
  reports=[("Dmytro Gladkyi (@gladimdim) on X, 2026-10-24","https://x.com/gladimdim/status/2113969530917539963",
   "\u201cMy Asus B9 laptop was sentenced and given to kids to jump on it. Turns out it is still good if Omarchy is running it. Omarchy is truly a miracle\u201d")]),
 dict(slug="lenovo-thinkpad-t490s",name="Lenovo ThinkPad T490s",distro="Omarchy",overall="Works",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="One owner on X says Omarchy runs great on their ThinkPad T490s (Core i7-8665U, 32GB RAM, 512GB NVMe SSD), which they bought used for $150. They note the battery was at 90% health, which describes the battery's wear rather than battery life under Linux. They find the build feels worse than a MacBook and point out it isn't modular, but like that it's slim. They don't say which components they checked, so every item below is still unknown.",
  reports=[("Alejandro (@doomcheeks666) on X, 2026-10-26","https://x.com/doomcheeks666/status/2114819445843771736",
   "\u201cThinkPad T490s / i7 8665u @ 4.8 GHz / 512 ssd nvme / 32gb drr4 ram. Got this for $150! It\u2019s like new, the ssd health is 100%, the battery is at 90% health. The feel is kinda ass compared to macbook, but the specs are nice. It is not modular, but it is slim! Omarchy runs great on it \U0001f60e\u201d")]),
dict(slug="surface-laptop-1st-gen",name="Microsoft Surface Laptop (1st Gen)",distro="Omarchy",overall="Works",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="One owner on X says they're still using their first-generation Surface Laptop and that it now runs Omarchy, because the machine doesn't support Windows 11. They don't say which CPU variant they have or which components they checked, so every item below is still unknown.",
  reports=[("Eric Winnington (@ThrowATwit) on X, 2026-10-27","https://x.com/ThrowATwit/status/2115160421242196136",
   "\u201cStill rocking my Surface Laptop (1st Gen) - It's running Omarchy now since it doesn't support Win11.\u201d (reply to @surface)")]),
dict(slug="lenovo-thinkpad-x200",name="Lenovo ThinkPad X200 (2008)",distro="Omarchy 4.5 rc2 (pre-release)",overall="Experimental",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="One owner on X installed the Omarchy 4.5 release candidate on an 18-year-old ThinkPad X200 (Core 2 Duo P8400, Intel GMA 4500MHD graphics, 6GB RAM, 128GB SSD) and says the install took 2 minutes 32 seconds. That's a report that it installs, not that everything works: they don't say how it runs day to day or which components they checked, so every item below is still unknown. It's marked experimental because it was a pre-release build on very old hardware.",
  reports=[("Jonny Heggheim (@jonnyheggheim) on X, 2026-10-28","https://x.com/jonnyheggheim/status/2115482194097414165",
   "\u201c@Omarchy 4.5rc2 on a ThinkPad X200 from 2008: installed in 2m 32s. Core 2 Duo P8400, GMA 4500MHD, 6 GB RAM, 128 GB SSD. Not bad for an 18-year-old laptop!\u201d")]),
dict(slug="macbook-pro-2016-touch-bar",name="Apple MacBook Pro 15\" with Touch Bar (2016, Intel)",distro="Omarchy",overall="Works (minor fix)",
  wifi=U,suspend=U,camera=U,audio="Needed fix (T1 chip firmware + speaker channel)",display="Owner says panel is excellent; runs at 4K",battery=U,
  summary="One owner (posting in Italian) installed Omarchy on a 15-inch Touch Bar MacBook Pro they believe is from 2016 and had it up and running in about five minutes. Sound needed a fix: they say a firmware piece for Apple's T1 chip was missing and the speaker channel had to be enabled, which an AI coding agent sorted out for them. They praise the screen, and say it runs a little warm with everything maxed at 4K, which they suspect is dust inside. They also warn that they skipped the step of keeping Apple's EFI partition, so read the install notes first. A second owner says Omarchy made their 2016 MacBook Pro usable again, without naming the screen size. Wi-Fi, suspend, camera and battery are still unreported.",
  reports=[("\U0001d676\U0001d676 (@ggcripto) on X, 2026-10-29 (Italian; our translation)","https://x.com/ggcripto/status/2115907647245578318",
   "\u201cI forgot I had an old 15\" MacBook Pro, one with the Touch Bar, I think it's from 2016. Dead for macOS by now, so I'm installing Omarchy. Up and running in 5 minutes. But since I'm the hasty type, I hadn't read about keeping Apple's EFI partition.\u201d"),
   ("@ggcripto follow-up replies on X, 2026-10-29 (Italian; our translation)","https://x.com/ggcripto/status/2115939700082868337",
   "\u201c\u2026codex solved it: a firmware piece for the damned T1 chip was missing, plus enabling the speaker channel.\u201d Earlier in the thread: \u201cThe panel on this MacBook is stratospheric. It runs a bit warm, but I suspect it's dirty inside\u201d and \u201cI'm at 4K with everything maxed and it warms up a little.\u201d (excerpts)"),
   ("Bjorn Dunkel (@bjorndunkel) on X, 2026-10-29","https://x.com/bjorndunkel/status/2115919534255440038",
   "\u201cOmarchy made my 2016 MacBook Pro work again. As I could not install the latest python to the ole intel Mac I switch to @omarchy\u201d (screen size not stated; post goes on to ask for TeamViewer help)")]),
dict(slug="asus-chromebook-c523n",name="ASUS Chromebook C523N",distro="Omarchy (installed after Debian, to fix partitions)",overall="Works (minor fix)",
  wifi=U,suspend=U,camera=U,audio="Needed setup (done by an AI agent over SSH; details not given)",display=U,battery=U,
  summary="One owner on X brought an old ASUS C523N Chromebook (8GB RAM) back to life with Omarchy. The Omarchy installer first failed with a \u201cno space\u201d error, so they installed Debian to sort out the disk partitions and then installed Omarchy over it. Audio needed configuring, which they had the Codex AI agent handle over SSH, and they don't say what the fix was. They also don't say whether they had to replace the Chromebook's firmware to boot Linux, which many Chromebooks need, so check that before you start. Wi-Fi, suspend, camera, display and battery are still unreported.",
  reports=[("Erdepfel (@Erdepfel) on X, 2026-10-30","https://x.com/Erdepfel/status/2116289435088343392",
   "\u201cHey @omarchy, my old ASUS C523N Chromebook is alive again! The installer reported \u2018no space,\u2019 so I installed Debian first to fix the partitions, then Omarchy. Codex handled the remaining setup and audio configuration over SSH. Now running Linux and Codex CLI on 8GB RAM.\u201d")]),
dict(slug="surface-pro-3",name="Microsoft Surface Pro 3 (2014)",distro="Omarchy",overall="Works",
  wifi=U,suspend=U,camera=U,audio=U,display="Works (owner says the touchscreen works with no setup)",battery=U,
  summary="One owner on X dug a 2014 Surface Pro 3 out of a cabinet and installed Omarchy on it. They call it a straightforward install with no blockers, and say the touchscreen just works: tapping through panels and switching workspaces with a finger, with no configuration. They describe it as smooth and also say location (GPS) works. Their one complaint was software, not hardware: Synology Drive has no on-demand sync on Linux. They said battery testing was next and haven't reported on it yet. Wi-Fi, suspend, camera, audio, the Type Cover keyboard and the pen are all still unreported.",
  reports=[("kurito.exe (@KuritoL) on X, 2026-10-31","https://x.com/KuritoL/status/2116520088970944891",
   "\u201c@omarchy is alive on my 2014 Surface Pro 3. The touchscreen just works. Tapping through panels, switching workspaces with my finger, no config at all. And everything feels smooth, GPS also works. The shortcuts are just there out of the box.\u201d \u2026 \u201cNext I will test how the battery holds up in normal use.\u201d (excerpts; emoji removed)"),
   ("@KuritoL follow-up reply on X, 2026-10-31","https://x.com/KuritoL/status/2116523341423206894",
   "\u201cWell, it was a pretty straightforward install. No blockers at all. I could have finished even sooner if I did not have personal stuff to deal with.\u201d")]),
dict(slug="lenovo-thinkpad-t470s",name="Lenovo ThinkPad T470s",distro="Omarchy",overall="Works (few details)",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="One owner on X (a consulting firm's account) pulled an old ThinkPad T470s with 16 GB of RAM and 1 TB of storage out of a drawer, installed Omarchy on it, and now uses it as their travel laptop for building applications. They report it in daily use but don't mention any specific hardware, so Wi-Fi, suspend, camera, audio, display, battery and the keyboard/trackpad are all still unreported. The rest of their thread is about Omarchy's built-in AI agent feature, not this laptop's hardware.",
  reports=[("Survis Consulting (@Survis_com) on X, 2026-10-30","https://x.com/Survis_com/status/2115987058741166535",
   "\u201cMy old Lenovo T470s was sitting in a drawer. 16 GB of RAM, 1 TB of storage, nothing to do. This week I installed Omarchy on it, an Arch Linux desktop from David Heinemeier Hansson built on Hyprland. Now it is my travel laptop for building applications.\u201d")]),
dict(slug="surface-go-2018",name="Microsoft Surface Go (2018)",distro="Omarchy",overall="Works",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="One owner on X installed Omarchy on a 2018 Surface Go that could barely run Windows, and says the install took five minutes and everything just worked. They now use it as a front end for AI agents (Claude, ChatGPT) with Tailscale to heavier machines. They don't say which CPU/storage variant they have or which components they checked, so every item below is still unknown. The Type Cover keyboard and the pen are also unreported.",
  reports=[("Mark Relph (@mrelph) on X, 2026-11-02","https://x.com/mrelph/status/2117394175125750119",
   "\u201cThis 2018 Surface Go barely ran Windows. Now it\u2019s a front end for AI agents. Omarchy installed in five minutes and everything just worked. Claude, ChatGPT and my agents, with Tailscale to the machines doing the heavy lifting. Saved from e-waste.\u201d")]),
dict(slug="surface-laptop-3",name="Microsoft Surface Laptop 3 (2019)",distro="Omarchy",overall="Works (minor fix)",
  wifi=U,suspend=U,camera=U,audio="Needed fix (startup; with linux-surface kernel, per one owner)",display=U,battery=U,
  summary="Two owners report Omarchy on a 2019 Surface Laptop 3. One on X says it runs perfectly fine, without naming which components they checked. Another on Reddit says it works well after installing the linux-surface kernel and applying a few tweaks so audio starts with the OS; they don't spell out those tweaks. A third Reddit commenter (same thread) says their 8GB Surface Laptop 3 runs great without the linux-surface kernel for anything they use, and they haven't tested the camera. Wi-Fi, suspend, camera, display, battery, Type Cover and pen are still unreported in detail; experiences with the Surface kernel appear to vary by owner.",
  reports=[("ymanyen3 (@ymanyen3) on X, 2026-08-19","https://x.com/ymanyen3/status/2090070452203061343",
   "\u201cAbsolutely agree. Omarchy is running perfectly fine on Surface Laptop 3 from 2019.\u201d (reply to DHH)"),
   ("r/omarchy comment by u/Alfrai, 2026-09-24","https://www.reddit.com/r/omarchy/comments/1wpaf6b/omarchy_on_surface_laptop/",
   "\u201cI have omarchy on my surface laptop 3, works like a charm after installing the Linux surface kernel and a few tweaks to make the audio start at the start of the OS\u201d"),
   ("r/omarchy comment by u/OligarchyAmbulance, 2026-09-25","https://www.reddit.com/r/omarchy/comments/1wpaf6b/omarchy_on_surface_laptop/",
   "\u201cI have an old 8GB Surface Laptop 3, absolutely, completely unusable on Windows. I installed Fedora and Omarchy and it runs great, no linux-surface kernel needed for anything I've run into (I haven't tested the camera but don't care about that. It totally brought the computer back to life.\u201d")]),
dict(slug="lenovo-thinkpad-t480",name="Lenovo ThinkPad T480 (2018)",distro="Omarchy",overall="Works (minor fix)",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery="Needed fix (dual-battery panel showed only one; owner had an AI agent rewrite the panel)",
  summary="Three owners on X report Omarchy on a ThinkPad T480. One calls it their portable compute / control-plane laptop and asks who has a better Omarchy machine. Another runs it as a home server. A third says the dual internal batteries only showed as one in Omarchy until they asked an AI agent to rewrite the battery panel, which took about five minutes and gave them a bar icon per battery. Wi-Fi, suspend, camera, audio and display are still unreported in detail.",
  reports=[("CompilingThings (@Compilethings) on X, 2026-10-30","https://x.com/Compilethings/status/2116222826080276868",
   "\u201cTell me a better laptop than a T480 running Omarchy. I'll wait.\u201d"),
   ("Karthik Raju (@karthikraju391) on X, 2026-10-15","https://x.com/karthikraju391/status/2110597761125261629",
   "\u201cMy agentmaxxing setup: - thinkpad t480 running omarchy as the home server\u2026\u201d (excerpt; post continues with other tools)"),
   ("Ruth Kant (@Ruth_Kant_) on X, 2026-10-31","https://x.com/Ruth_Kant_/status/2116582360812867659",
   "\u201cMy T480 has two batteries, Omarchy only showed one. I justz told it to rewrite the battery panel to include more than one battry. Five minutes later, it was done, and I even had an individual bar icon for each battery.\u201d")]),
dict(slug="dell-xps-13-2026",name="Dell XPS 13 (2026)",distro="Omarchy",overall="Works",
  wifi=U,suspend="Owner says power states work (one owner, no detail)",camera=U,audio=U,display=U,battery=U,
  summary="Three owners on X say Omarchy runs well on a newly released Dell XPS 13. One names the 2026 Wildcat Lake model with 16GB of RAM and calls it really nice. Another says everything, including the power states, just works and uses it as a light client laptop. A third runs it next to a desktop and says the XPS 13 is so snappy they barely want the desktop. None of them say which components they tested, so Wi-Fi, camera, audio, display and battery life are still unreported in detail. Only one post names the Wildcat Lake chip, so the other two are assumed to be the same new XPS 13 but don't say so.",
  reports=[("Oliver Allpress (@OliverAllpress) on X, 2026-11-05","https://x.com/OliverAllpress/status/2118463678735585597",
   "\u201cI have the 2026 Wildcat lake Dell XPS13 16GB and its really nice with Omarchy.\u201d (reply)"),
   ("Jason Milldrum (@NT7S_Jason) on X, 2026-11-05","https://x.com/NT7S_Jason/status/2118451582497075668",
   "\u201cI got the XPS13 thanks to DHH's recommendation to run Omarchy and it's primo, highly recommended light client laptop. Heavy work relegated to a shed PC on my Tailnet. Big ups to Dell for supporting Omarchy on this hardware. Everything, including the power states, just work.\u201d"),
   ("Yael Ossowski (@YaelOss) on X, 2026-11-05","https://x.com/YaelOss/status/2118442514025722165",
   "\u201ci run omarchy on an old Ryzen desktop computer with 32GB RAM and have another instance on a brand-new xps 13 with 16GB RAM. the XPS 13 is so snappy I really don't even want the desktop anymore (apart from massive HDD space). Dell makes great products, and @omarchy just works\u201d")]),
dict(slug="macbook-pro-m1-2020",name="Apple MacBook Pro 13\" (M1, 2020)",distro="Omarchy 4.5 (native M1)",overall="Works (minor fix)",
  wifi="Works (owner reports plane Wi-Fi)",suspend=U,camera=U,audio="Speakers work; mic needed fix (apple_sep driver, per one owner)",display="Works (Studio Display, per one owner)",battery=U,
  summary="Four owners on X report Omarchy on an M1 MacBook Pro (the 2020 13-inch with Touch Bar). One, an ex-Apple employee, says Wi-Fi (including on a plane), speakers, Apple Music and AirDrop all work, calls it super fast, and earlier showed Touch ID working after some patching; they also say a Studio Display works and that Omarchy makes the Touch Bar useful. Another owner fixed the built-in mic, which showed up but recorded silence until they loaded the apple_sep driver in read-only mode so the Secure Enclave could pass audio. A third installed Omarchy 4.5 after native M1 support landed: the installer still had a few bugs but finished, and a fourth says an older M1 MacBook Pro runs very nicely. Suspend, camera and battery life are still unreported in detail. Screen size is taken from the 2020 M1 MacBook Pro line (13-inch with Touch Bar); owners say \"M1 MacBook Pro\" without always naming inches.",
  reports=[("Todd Dailey (@twid) on X, 2026-11-06","https://x.com/twid/status/2118757257370644839",
   "\u201cAfter 22 years of working for Apple and always traveling with a Mac laptop, this weekend I brought a Mac but not macOS. My M1 MacBook Pro is running Omarchy Linux. Everything works! WiFi on the plane, Apple Music, speakers, airdrop. It\u2019s super fast\u2026\u201d (excerpt from longer post)"),
   ("Todd Dailey (@twid) on X, 2026-11-03","https://x.com/twid/status/2117425191685124541",
   "\u201cTouchID on Omarchy on M1 MacBook Pro! Everything works now, speakers, Studio Display, Airdrop! Really great Omarchy system- if you can find one with 16GB on eBay and don\u2019t mind patching a few things it\u2019s awesome!\u201d"),
   ("Stonekeep4ever (@Stonekeep458291) on X, 2026-11-02","https://x.com/Stonekeep458291/status/2117268641561432173",
   "\u201cFixed my M1 MacBook Pro's built-in mic on Omarchy today. The mic showed up but recorded pure silence. The cause: the Secure Enclave chip sits in the mic's signal path and has to be switched on first. Fix: load the apple_sep driver in read-only mode. Works!\u201d"),
   ("Gleydson (@g13ydson) on X, 2026-11-06","https://x.com/g13ydson/status/2118737506124370417",
   "\u201cOmarchy 4.5 dropped yesterday with native M1 support, so I gave it a shot on my MacBook. It took a bit to get going and the installer still has a few bugs, but it worked in the end. Now I\u2019ve got Omarchy Linux running on my M1 MacBook PRO :)\u201d"),
   ("John Engates (@jengates) on X, 2026-11-07","https://x.com/jengates/status/2118904627907482096",
   "\u201cI installed Omarchy Linux on my old M1 Macbook Pro and it's very nice. Will be my weekend project to master this thing. Thanks @dhh\u201d")]),
dict(slug="macbook-air-m1-2020",name="Apple MacBook Air (M1, 2020)",distro="Omarchy 4.5 (native M1)",overall="Works",
  wifi=U,suspend=U,camera=U,audio="Mixed (one owner says audio works perfectly; another says the internal mic showed no input on 4.5)",display="Works (USB-C to HDMI external monitor, per one owner)",battery=U,
  summary="Five owners on X report Omarchy on an M1 MacBook Air (the 2020 13-inch). One says installing it made the laptop feel like new again and calls it blazing fast. Another did a clean install of Omarchy 4.5 with the project's native macOS installer app after running an earlier Quattro alpha, and called the 4.5 install very polished; the same owner later said the internal microphone was selected but showed no input (including with Superwhisper), and they confirmed the mic still works in macOS. A third says a DMG install ran flawless out of the box, including audio, was super snappy, and is set up to dual-boot. A fourth says their M1 Air has a new life and calls Omarchy ridiculously smooth. A fifth says it's really cool on an MBA M1 and that connecting a USB-C to HDMI monitor (via something they call aurora) works. Wi-Fi, suspend, camera and battery life are still unreported in detail. The M1 MacBook Air was only sold as a 13-inch; owners say \"M1 MacBook Air\" without always naming inches.",
  reports=[("Dan Eriksson (@erikssondan) on X, 2026-11-06","https://x.com/erikssondan/status/2118771371090096285",
   "\u201cFinally! @omarchy installed on my MacBook Air M1. It feels like new again. Blazing fast. And I don't have to use MacOS anymore. Thank you!\u201d"),
   ("theRealDarkHorse (@jeffreydsauer) on X, 2026-11-06","https://x.com/jeffreydsauer/status/2118743680228147543",
   "\u201cCongrats to @OmarchyMac team for releasing the new native macOS Installer app! I was running an earlier Quattro alpha version, and just finished a clean install of macOS, and install of Omarchy 4.5 on my 2020 M1 Macbook Air. Wow! Very polished!\u201d"),
   ("@jeffreydsauer follow-up replies on X, 2026-11-06","https://x.com/jeffreydsauer/status/2118755981551378573",
   "\u201cDoes the M1 Macbook Air microphone work on Omarchy 4.5 with Superwhisper? I have it selected, but I do not see any input happening\u201d Then: \u201cSo... I booted into macOS to verify the internal Macbook Air mic works, and it does. Back in omarchy now, having an agent try to diagnose why I can no audio from the internal mic...\u201d"),
   ("flyonthewall (@flyonthewa87725) on X, 2026-11-04","https://x.com/flyonthewa87725/status/2118105787398766642",
   "\u201cI ran a easy DMG install on my macbook air m1. Runs flawless right out the box everything including audio works perfectly. Super snappy. Its set up to dual boot but im sure i wont be using Macos\u201d"),
   ("Peter Skaronis (@skaronis) on X, 2026-11-05","https://x.com/skaronis/status/2118436081796534506",
   "\u201cMy M1 MacBook Air has a new life. Awesome work @dhh Omarchy has tamed Linux. Ridiculously smooth. We can truly fix everything.\u201d"),
   ("Ayush Sanj (@AyushSanj) on X, 2026-10-20","https://x.com/AyushSanj/status/2112496916898656384",
   "\u201c@omarchy in mba m1, its really cool. tried aurora to connect usb c to hdmi monitor, works.\u201d")]),
dict(slug="acer-swift-3",name="Acer Swift 3 (14-inch, SF314 series)",distro="Omarchy (3.0.2 for one owner; version not stated by the other)",overall="Works (few details)",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="Two owners report Omarchy installed and running on an Acer Swift 3, but they have different generations of it. One dug out a 2020 Acer Swift 3 after their M4 MacBook crashed repeatedly and now uses the Swift 3 with Omarchy to run AI agents, local CI and code reviews, saying it handled 20+ merged PRs and 2 releases in a day. The other installed Omarchy 3.0.2 on a Swift 3 SF314-71 with 16GB of RAM; their USB stick's built-in UEFI check flagged two missing EFI files, but they went ahead and called the install smooth and successful, and DHH replied that with a matching checksum it looked like a false alarm. Neither owner says how Wi-Fi, suspend, the camera, audio, the display or battery life behave, so those are unknown. The 2020 owner doesn't give the exact model number or chip, so it may not be the same hardware as the SF314-71.",
  reports=[("Abel Ayalew (@nabroleonx) on X, 2026-11-06","https://x.com/nabroleonx/status/2118755997988601888",
   "\u201cmy M4 crashed 5+ times in one day trying to run agents + local CI so I dug out my 2020 Acer Swift 3 and put Omarchy on it. it's now running our agents, CI and code reviews: 20+ PRs merged and 2 releases shipped today\u201d"),
   ("@kvidaxl on GitHub (basecamp/omarchy issue #2255), 2025-10-06","https://github.com/basecamp/omarchy/issues/2255",
   "Acer Swift 3 (SF314-71, 16GB RAM), omarchy-3.0.2.iso written with Rufus: the USB's UEFI media check reported 2 missing EFI files, but \u201cDespite the failed tests, I proceeded with the installation, which was smooth and successful.\u201d DHH replied: \u201cIf you have the right sha, and the installation works, that seems like a false alarm to me from that tool.\u201d")]),
dict(slug="dell-latitude-7440",name="Dell Latitude 7440 (2023)",distro="Omarchy (4.0.0-1 for one owner; version not stated by the other)",overall="Works (Bluetooth quirk)",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="Two owners report Omarchy running on a Dell Latitude 7440. One installed it on his 82-year-old dad's 7440 as a birthday gift, saying the install was \u201creally smooth\u201d, and about a week later called Omarchy \u201csmooth as butter\u201d on the old Latitude he set up for his dad (that later post doesn't repeat the model). The other, on Omarchy 4.0.0-1 with an Intel AX211 wireless card, found one real gotcha: turning Bluetooth off from the Omarchy panel removes the Bluetooth radio completely, and neither the panel toggle nor rfkill unblock brings it back; only a suspend/resume or a reboot does. That GitHub issue is now closed, but we haven't confirmed whether this Dell-specific case is fixed. Nobody here reports on suspend in general, the camera, audio, the display or battery life, so those are unknown.",
  reports=[("Dragos Roua (@dragosroua) on X, 2026-10-31","https://x.com/dragosroua/status/2116467421426971049",
   "\u201cJoining the crowd and installing @omarchy by @dhh on my dad\u2019s Dell Latitude 7440\u2026 He also uses a laptop, for chess and searching stuff online, every single day.\u201d (excerpt); in a reply the same morning: \u201cIt was really smooth the install.\u201d"),
   ("Dragos Roua (@dragosroua) on X, 2026-11-06","https://x.com/dragosroua/status/2118608152161587706",
   "\u201c@omarchy is an absolute beast, I installed it for my dad on an old Dell Latitude. Smooth as butter.\u201d (model not repeated in this post)"),
   ("@oren on GitHub (basecamp/omarchy issue #6956), 2026-08-19","https://github.com/basecamp/omarchy/issues/6956#issuecomment-5340352331",
   "\u201cDell Latitude 7440, Omarchy 4.0.0-1, kernel 7.1.8-arch1-3, Intel AX211\u2026 Neither `rfkill unblock bluetooth` nor `omarchy-bluetooth-power on` recovers it\u2026 Only a suspend/resume or reboot brings the radio back.\u201d (excerpt)")]),
 dict(slug="lenovo-thinkpad-p14s",name="Lenovo ThinkPad P14s (Gen 2 and other generations)",distro="Omarchy (version not stated)",overall="Works (wake quirk)",
  wifi=U,suspend="Mixed (one Gen 2 owner reports unpredictable wake-up)",camera=U,audio=U,display="Works with external displays (one Gen 2 owner)",battery="One owner says excellent (generation not stated)",
  summary="Several owners on X run Omarchy on a ThinkPad P14s. The most detailed is a Gen 2 owner who uses it full time with external displays, though in September he listed \u201cunpredictable wake-up\u201d as something he still needed to fix; he doesn't say whether his is the Intel or AMD version. Another owner of an AMD P14s (generation not stated) says the install was straightforward once Secure Boot was turned off, and that setting up the fingerprint reader let him skip typing his password. A third says battery and performance are excellent, and a fourth, who traded in a MacBook Air M3 for a P14s, says a few days in he could move his development work back onto the laptop. One Ryzen P14s owner reports one app-specific problem: YouTube live streams inside VRChat freeze after about 10 seconds. Wi-Fi, camera and audio aren't mentioned by anyone. Not an owner report, but useful: NixOS's hardware config for the Gen 2 AMD model says to set the firmware's Sleep State to \u201cLinux\u201d for suspend to work, which may be worth checking if wake-up misbehaves.",
  reports=[("JjP (@DoppioJP) on X, 2026-11-07","https://x.com/DoppioJP/status/2119134237874172000",
   "\u201cI\u2019ve been using full time ThinkPad P14s Gen 2 with Omarchy, external displays, with a mouse and Lofree keyboard\u2026\u201d (excerpt; Intel or AMD not stated)"),
   ("JjP (@DoppioJP) on X, 2026-09-21","https://x.com/DoppioJP/status/2102176813170512007",
   "Listed among fixes awaiting attention: \u201cunpredictable wake-up of Omarchy on ThinkPad P14s Gen 2\u201d (no further details given)"),
   ("RT (@hardrocktan) on X, 2026-09-04","https://x.com/hardrocktan/status/2095716930632266238",
   "\u201cGot a Thinkpad P14s AMD. Set Secure Boot Off. Flash the latest ISO of Omarchy. Install. Setup finger print (this enable you skip entering the password for everything)\u201d (generation not stated)"),
   ("Stephen Edginton (@StephenEdginton) on X, 2026-08-12","https://x.com/StephenEdginton/status/2087643358537617773",
   "\u201c\u2026the battery and performance on thinkpad p14s is excellent on Omarchy\u201d (excerpt; generation not stated)"),
   ("TIE (@kurtszt) on X, 2026-09-02","https://x.com/kurtszt/status/2095148863464280435",
   "Posted in Chinese; our translation: traded in a MacBook Air M3 for a ThinkPad P14s, installed Omarchy and used it for a few days, and feels he can move his development back onto the laptop instead of always SSHing into his desktop. (Generation not stated.)"),
   ("@DrKai_Lab on X, 2026-07-25","https://x.com/DrKai_Lab/status/2080829483159089273",
   "Posted in Japanese; our translation: on a ThinkPad P14s (Ryzen) running Omarchy, YouTube live streams played through iwaSync in VRChat freeze after about 10 seconds, and changing options didn't fix it. (Generation not stated.)"),
   ("NixOS hardware config for P14s Gen 2 AMD (context, not an owner report)","https://github.com/NixOS/nixos-hardware/blob/master/lenovo/thinkpad/p14s/amd/gen2/default.nix",
   "Code comment: \u201cFor suspending to RAM, set Config -> Power -> Sleep State to \u2018Linux\u2019 in EFI.\u201d")]),
dict(slug="dell-latitude-7350-detachable",name="Dell Latitude 7350 Detachable (Intel, 2-in-1 tablet)",distro="Omarchy (version not stated) plus the owner's published fix repos",overall="Works (needs fixes)",
  wifi=U,suspend="Works with the owner's audio fixes; it adds lock-then-sleep and timed hibernation",camera="Partial (needs fixes; not exposed through PipeWire)",audio="Works after fixes (no sound out of the box for this owner)",display="Works (owner sets the 2880x1920 panel to 2x; Chromium shows faint artifacts, unresolved)",battery=U,
  summary="One owner, Greg Yeutter, runs Omarchy on a Dell Latitude 7350 Detachable, a Surface-style Intel tablet with a keyboard cover, and he has published two public repos with everything he had to change. The biggest problem was sound: with the camera package Omarchy installs, the audio system stalled on the camera's raw devices and there was no sound at all until he disabled PipeWire's camera monitor, which means apps that go through PipeWire can't see the cameras (apps that open the camera directly still work). The built-in microphone could also lock up the sound card after suspend/resume; he fixed that by swapping in a newer kernel driver, which then passed his recording and suspend/resume tests. He also tamed volume buttons that jumped several steps per tap, set the high-resolution screen to exactly 2x, added finer low-brightness steps, and made the on-screen keyboard detect when the keyboard cover is attached. His separate tablet repo adds the on-screen keyboard, touch window moving and resizing, screen rotation, and a lock-screen PIN pad. Still open on his list: faint display artifacts in Chromium and an infrared camera that only works with an experimental driver. He doesn't say how Wi-Fi or battery life are, so those are unknown. This is more of a tinkerer's machine than a plug-and-play one, but every fix is written down.",
  reports=[("Greg Yeutter (@GregYeutter) on X, 2026-10-14","https://x.com/GregYeutter/status/2110366489329246448",
   "\u201cPicked up a Dell 7350 detachable. A little less complex due to being on Intel, but I've been working on some tablet optimizations\u2026 and device-specific optimizations\u201d (excerpt; links to his two repos below)"),
   ("Greg Yeutter (@GregYeutter) on X, 2026-10-15","https://x.com/GregYeutter/status/2110875843635683680",
   "\u201cI've got Omarchy on a Dell Latitude 7350 Detachable (Surface-style device with Intel Chip). Trying to make Omarchy work well with touch\u201d"),
   ("yeutterg/omarchy-dell-latitude-7350-detachable on GitHub (owner's fix repo)","https://github.com/yeutterg/omarchy-dell-latitude-7350-detachable",
   "README: \u201cWorking sound: camera monitor disabled, stable upstream microphone driver\u201d; CHANGES.md: with the camera package, WirePlumber \u201cstalls its event queue on the ~48 raw IPU6 camera nodes\u2026 so there is no sound\u201d; known issues list Chromium display artifacts (\u201cThe issue remains unresolved\u201d) and an infrared camera running on an experimental driver. (excerpts)"),
   ("yeutterg/omarchy-tablet on GitHub (owner's tablet repo)","https://github.com/yeutterg/omarchy-tablet",
   "Generic tablet layer for Omarchy: on-screen keyboard that pops up when the cover is detached, Stay Awake with the cover closed, lock-screen PIN pad, touch move/resize of windows, and screen rotation from the accelerometer. (summary)")]),
dict(slug="macbook-air-m3",name="Apple MacBook Air (M3, 2024)",distro="Omarchy 4.5 (native Apple Silicon; one owner used 4.5 RC3)",overall="Works (minor fixes)",
  wifi=U,suspend="Mixed (one owner: unreliable and power-hungry; another got reliable sleep after his own fixes)",camera=U,audio=U,display="Works on the built-in screen; external USB-C monitor not working for two owners; brightness keys broken on one stock install",battery="Mixed (higher drain during sleep than macOS for one owner; no runtime figures given)",
  summary="Omarchy 4.5 added native support for M-series MacBooks, and several M3 MacBook Air owners posted about it on X in early November 2026. Installs went smoothly for most of them: one owner says it \u201cwent really smoothly,\u201d another says it runs well and the Mesa graphics driver works, though it lacks the polish of macOS. The two problems that came up more than once are external monitors and sleep. Two owners could not get an external monitor working over USB-C, and one owner on the 4.5 RC3 pre-release found sleep unreliable, sometimes not kicking in at all, and draining more power than macOS. A different owner says he got reliable sleep, AirDrop and AirPlay working with some AI-assisted fixes (for AirPlay he rebuilt a menu-bar plugin for ARM). A fourth owner reports that on the stock install of an M3 Air (model identifier Mac15,13) the brightness keys don't work because the display driver can't find the backlight; a custom kernel build fixes it but has to be rebuilt after every kernel update. No one in these reports said how Wi-Fi, the webcam, speakers or battery runtime compare, so those are unknown. Good for a tinkerer who mainly uses the built-in screen; check external-monitor status before relying on it.",
  reports=[("kaimi (@kaimi_local) on X, 2026-11-04","https://x.com/kaimi_local/status/2118080538627977252",
   "\u201cInstalled Omarchy 4.5 RC3 on my M3 MacBook Air today! It worked!\u2026 Sleep/suspend mode is unreliable, consumes much more power than on macOS, and sometimes doesn\u2019t kick in at all\u2026 External monitor is not working\u201d"),
   ("Karl (@ClockerMountain) on X, 2026-11-05","https://x.com/ClockerMountain/status/2118317064767017049",
   "\u201cAnd now I'm writing from my m3 macbook air. It went really smoothly.\u201d"),
   ("Omer Muneer Qazi (@omermuneer) on X, 2026-11-05","https://x.com/omermuneer/status/2118437118469124236",
   "\u201cBrightness keys don't work on the stock install (M3 Air, Mac15,13)\u2026 Your custom build fixes it, but it has to be rebuilt after every kernel update.\u201d (excerpt)"),
   ("john omar (@johnomarkid) on X, 2026-11-07","https://x.com/johnomarkid/status/2118860424376652136",
   "\u201cI got Omarchy running on my M3 Macbook Air. Everything is working except connecting to my external Dell monitor via the usb-c port.\u201d"),
   ("SC (@sierracharlie24) on X, 2026-11-07","https://x.com/sierracharlie24/status/2118881484711100681",
   "\u201cAirplay installed in the menu bar but didn't work. AI rebuilt Doubletake from x86 to arm\u2026 Now I can airplay to other macs and apple tv's\u201d (excerpt)"),
   ("SC (@sierracharlie24) on X, 2026-11-08","https://x.com/sierracharlie24/status/2119488566585860455",
   "\u201cI can confirm Omarchy running smoothly an M3 MacBook Air. And with some AI we have reliable sleep, airdrop, and airplay working.\u201d"),
   ("RGW (@RGWorldz) on X, 2026-11-09","https://x.com/RGWorldz/status/2119744344198705609",
   "\u201cOmarchy runs well on the Macbook Air M3, Mesa driver works, though it still lacks the polish and fluidity of MacOS.\u201d")]),
dict(slug="lenovo-thinkpad-x1-carbon",name="Lenovo ThinkPad X1 Carbon (Gen 3 through Gen 13 Aura)",distro="Omarchy (version not stated by these owners)",overall="Works (fingerprint varies)",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="Seven owners on X posted about running Omarchy on a ThinkPad X1 Carbon between late October and mid November 2026, on generations from the 2015 Gen 3 up to the current Gen 13 Aura. All of them are happy with it. One owner uses a Gen 10 with 32GB of RAM, which he says cost him about $300, as his main machine; another installed it on a Gen 13 Aura in 12 seconds; a third revived a 2021 model with 32GB and an i7 that had sat unused because Windows got slow, and says it feels like new. Owners of a Gen 3 and a Gen 5 say their old machines have never felt so fast, and one person runs Omarchy on two X1 Carbons that he says work perfectly. The only problem reported is the fingerprint reader: on a Gen 3 the owner couldn't get it working (it didn't work for him under Ubuntu either), and on the 2021 model the fingerprint setup prompt threw an error on first boot until he ran 'omarchy update'. None of these owners said how Wi-Fi, sleep, the webcam, speakers or battery life behave, so those are unknown, and specific generations may differ. A cheap used Gen 9 or Gen 10 looks like a sensible pick from these reports, but check the exact generation before buying.",
  reports=[("Pablo Barrera (@PabloBarrera) on X, 2026-10-24","https://x.com/PabloBarrera/status/2114165760331235762",
   "\u201cThinkpad X1 Carb\u00f3n 5th generation NEVER worked so fast.\u201d (excerpt)"),
   ("Oakweb (@oakweb3) on X, 2026-10-28","https://x.com/oakweb3/status/2115431695218544678",
   "\u201c2 X1 carbon laptops that work perfect on it.\u201d (excerpt; generations not stated)"),
   ("Clawdius Maximus (@Clawd_Max) on X, 2026-11-04","https://x.com/Clawd_Max/status/2118145545483235578",
   "\u201cI threw Omarchy on an aging X1 Carbon (3rd Gen), replacing Ubuntu. It's actually pretty nice. Can't get the fingerprint scanner working, but I couldn't under Ubuntu, either.\u201d (excerpt)"),
   ("Josef Andre (@josefandre_) on X, 2026-11-04","https://x.com/josefandre_/status/2118211627241878010",
   "\u201chad this 2021 X1 Carbon with 32GB RAM and an i7 sitting around unused for years because Windows got slow af\u201d"),
   ("Josef Andre (@josefandre_) on X, 2026-11-06","https://x.com/josefandre_/status/2118707259475910948",
   "\u201cfirst thing I clicked after booting into Omarchy was the fingerprint setup notification, which threw an error\u2026 running 'omarchy update' fixed it\u2026 otherwise loving it!\u201d (excerpt)"),
   ("spaceshipdev (@spaceshipdev) on X, 2026-11-07","https://x.com/spaceshipdev/status/2119012624788488660",
   "\u201cMy touchscreen Lenovo x1 Carbon Gen 3 (11 years old) has never felt so good on Omarchy\u201d (excerpt)"),
   ("borodutch (@backmeupplz) on X, 2026-11-12","https://x.com/backmeupplz/status/2120923887227789327",
   "\u201ci main my thinkpad x1 carbon gen 10 with 32gb ram for like $300\u201d"),
   ("bmo (@teamo_cheems) on X, 2026-11-12","https://x.com/teamo_cheems/status/2121005569251365283",
   "\u201cInstalled on my x1 carbon 13 aura in ... get this... 12 seconds.\u201d (excerpt)")]),
dict(slug="framework-laptop-12",name="Framework Laptop 12 (13th Gen Intel, 2-in-1)",distro="Omarchy",overall="Works (touchpad quirk)",
  wifi=U,suspend="Mixed (touchpad can stop working after resume/hibernate)",camera=U,audio=U,display="Works (no auto-rotation without add-on)",battery="One owner reports ~0.4\u20130.6%/hour standby drain",
  summary="Several owners run Omarchy on Framework's small 12-inch convertible and like it. One owner says it runs perfectly apart from screen rotation, which he fixed with his own add-on, and reports very low standby drain of about 0.4 to 0.6% per hour; another owner installed it in August 2026 and was still using it in mid November; and a Reddit user says it works well but suggests shrinking Hyprland's window margins because the screen is small. Another user found tiling a bit cramped on the small screen but saw no major bugs. The one recurring problem is the touchpad: two owners (one says he is on Omarchy's 'Quattro' release) found the pointer vanished or would only move down and to the right after install, some cold boots, or waking from hibernation, and a third saw a similar problem after resuming from suspend. A reboot clears it, and both detailed reports work around it by re-binding the touchpad driver, which one of them runs automatically at boot and on resume. Omarchy itself does not auto-rotate the screen or show an on-screen keyboard in tablet mode; owners use third-party add-ons (FW12Rotate, Gimbal) for that. Owners report on 13th Gen Intel models (i3-1315U, i5-1334U); nobody here reports on the newer board yet. Wi-Fi, webcam and speakers weren't covered in these reports, so they are unknown.",
  reports=[("2disbetter (@2disbetter) on X, 2025-08-04","https://x.com/2disbetter/status/1952390844956172514",
   "\u201cI can finally say that I've joined the Omarchy revolution. Runs perfectly on a Framework 12! The next step is to see if I can get hibernation working on here.\u201d"),
   ("2disbetter on the Framework Community forum, 2025-09-28","https://community.frame.work/t/2025-linux-distro-survey-framework-laptop-12/75273/16",
   "\u201cit runs PERFECTLY on the Framework 12 (minus rotation, but this fixes that: \u2026 FW12Rotate\u2026) In fact, I am seeing the best standby power out of all of Framework\u2019s device on the FW 12 running Omarchy. I am seeing about ~.4-.6% battery drain per hour on it.\u201d (excerpt; his rotation add-on is at github.com/2disbetter/FW12Rotate)"),
   ("u/cmonkey on r/framework, 2025-09-13","https://www.reddit.com/r/framework/comments/1nf12nu/is_omarchy_good_for_the_framework_12/",
   "\u201cIt works well. I use it on my 12. Because the screen is smaller, you may want to adjust your hyprland conf to reduce margins.\u201d"),
   ("Vortex Linux (@VortexLinux) on X, 2025-08-28","https://x.com/VortexLinux/status/1961210203820757081",
   "\u201cIve had a little bit of a harder time tiling stuff on a FW12 and still being comfy enough to use the apps. But it's beautiful and I saw no major bugs when I tried it!\u201d (excerpt)"),
   ("Willem (@wlmiddelkoop) on X, 2026-08-24","https://x.com/wlmiddelkoop/status/2091854679265218744",
   "\u201cOmarchy on Framework 12 Bubble Gum installed in 1m01s\u2026 The mouse cursor is hidden / invincible after install.\u201d (excerpt)"),
   ("Willem (@wlmiddelkoop) on X, 2026-08-24 (follow-up)","https://x.com/wlmiddelkoop/status/2091867362685259846",
   "\u201cw00t w00t, we got a fix.\u201d His posted diagnosis: the trackpad was stuck in legacy mouse-emulation mode instead of Precision Touchpad mode, so the pointer could only move right and down; the workaround is re-binding the touchpad driver, which he notes is \u201ca workaround, not a cure\u201d (paraphrase of a long post)"),
   ("Sven_Mathieu on the Framework Community forum, 2026-08-24","https://community.frame.work/t/84334",
   "Thread \u201cFramework 12 + Omarchy Quattro dead touchpad after hibernation / reboot\u201d (i5-1334U, BIOS 03.07): \u201cOn some cold boots and after resuming from hibernation the framework 12 touchpad appears dead\u2026 Keyboard and touchscreen keep working. A reboot clears it every time.\u201d He fixes it by unbinding and re-binding the touchpad in hid-multitouch, run at boot and from a system-sleep hook (excerpt/paraphrase)"),
   ("W4HO (@W4HO_) on X, 2026-11-15","https://x.com/W4HO_/status/2121908217437728798",
   "\u201cMy Framework 12 had a similar prob after resuming from suspend in Omarchy\u201d (replying to a report of the pointer disappearing after resume)"),
   ("Willem (@wlmiddelkoop) on X, 2026-11-13","https://x.com/wlmiddelkoop/status/2121124368910602549",
   "Says he uses his \u201cFramework 12 running Omarchy\u201d alongside his other devices day to day (paraphrase)"),
   ("Gimbal add-on (third-party, context)","https://github.com/mechanicsunlocked/gimbal",
   "Third-party Omarchy plugin: \u201cTurns a Framework Laptop 12 into a real tablet on Omarchy\u201d with rotation, an on-screen keyboard and a lock-screen keypad. Not part of Omarchy itself.")]),
dict(slug="lenovo-thinkpad-e14",name="Lenovo ThinkPad E14 (Gen 3 and Gen 6 reports)",distro="Omarchy (version not stated by most owners)",overall="Works (fingerprint varies by sensor)",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="Owners of Lenovo's budget ThinkPad E14 report Omarchy installs quickly and runs well. Two Reddit users with the E14 Gen 6 say it works great or very good, and an E14 Gen 3 owner on X says the install took 31 seconds. The main thing that varies is the fingerprint reader. One E14 owner on Reddit (generation not stated) says the sensor, which he never got working on GNOME, worked out of the box on Omarchy, and Omarchy's changelog lists added support for the E14 Gen 6 sensor. But an open Omarchy bug report says the ELAN 04f3:0c4b reader used in E14/E15 Gen 3 and Gen 4 machines enrolls fine and then never matches with the stock driver; the reporter (on an E15 Gen 3) fixed it by switching to Lenovo's proprietary libfprint-tod driver from the AUR. Another E14 owner on X simply uses a USB fingerprint reader for sudo and 1Password. Wi-Fi, sleep, webcam, audio, display and battery weren't covered in these reports, so they are unknown.",
  reports=[("u/Livid-Resolve-7580 on r/omarchy, 2026-02-06","https://www.reddit.com/r/omarchy/comments/1qxj4fo/linux_laptop_omarchy_suggestions/",
   "\u201cI currently have a ThinkPad E14 gen 6 running it. It works great for me so far.\u201d"),
   ("u/vicious425 on r/omarchy, 2026-02-06 (same thread)","https://www.reddit.com/r/omarchy/comments/1qxj4fo/linux_laptop_omarchy_suggestions/",
   "\u201cthinkpad e14 gen6 works very good for me\u201d"),
   ("Rubar Mohammad (@rubar_mohammad) on X, 2026-11-13","https://x.com/rubar_mohammad/status/2121220062816211415",
   "\u201cIt took 31s for me. On a thinkpad E14 gen3\u201d (about the Omarchy install; excerpt)"),
   ("r/omarchy post, about September 2026 (Reddit shows \u201c2mo ago\u201d; generation not stated)","https://www.reddit.com/r/omarchy/comments/1wq2pim/omarchy_reminded_me_my_thinkpad_has_a_fingerprint/",
   "\u201cWhen I first bought this ThinkPad E14, I tried to get the fingerprint sensor working but couldn't\u2026 I installed Omarchy a week ago\u2026 the fingerprint sensor just worked out of the box.\u201d (excerpt)"),
   ("smellman (@smellman) on X, 2026-10-26","https://x.com/smellman/status/2114652172990496883",
   "Japanese post: with Omarchy on a ThinkPad E14 and a USB fingerprint device, he got fingerprint login working for 1Password and sudo (translation; he used an external USB reader, not the built-in one)"),
   ("jcperdomoybarra on omacom/omarchy GitHub issue #7483, 2026-08-19 (context)","https://github.com/omacom/omarchy/issues/7483",
   "Open issue \u201cELAN 04f3:0c4b fingerprint reader never matches under stock libfprint (ThinkPad E14/E15 Gen 3/4)\u201d: enrollment completes but verify \u201cNEVER matches\u201d; switching to Lenovo's proprietary libfprint-tod driver gave \u201c10/10 fprintd-verify passes\u201d. Reporter's machine: ThinkPad E15 Gen 3 (AMD), Omarchy 4.0.0 (excerpt)"),
   ("Omarchy v3.1.0 release notes, via Omarchy News (context)","https://omarchynews.com/posts/96-v310",
   "Changelog line: \u201cAdd support for Thinkpad E14 Gen 6 fingerprint sensor\u201d")]),
dict(slug="hp-elitebook-840",name="HP EliteBook 840 (G3, G4, G7 and G8 reports)",distro="Omarchy (Omarchy 4 for one owner; version not stated by the others)",overall="Works (fingerprint varies by generation)",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="HP's 14-inch business EliteBook 840 is a common cheap used laptop, and owners of several generations report Omarchy installing quickly and running well. A 2016 840 G3 installed in 5 minutes 27 seconds; an 840 G4 owner on Omarchy 4 says it feels three to four times faster than Windows 11 with no fan noise; an 840 G7 owner (10th-gen i7, 32GB RAM) says it is very fast, can charge over USB-C as well as from its standard power adapter, and that the fingerprint reader worked automatically; another G7 owner on Reddit got it working nicely; and an 840 G8 owner moved the same Omarchy install (442 days old) onto the machine along with the old SSD and RAM. One owner of both an 840 and a 15.6-inch 850 says Omarchy is great on both but prefers the wider screen for tiling. Fingerprint support differs by generation: an open Omarchy packaging issue says the G6 generation's Synaptics/Validity reader (USB 06cb:00b7, listed for the EliteBook 840 G6) has no driver in stock libfprint, so enrollment fails; the reporter got an unmerged upstream driver working on the closely related 745 G6, not an 840. On the 840 G4, one owner built a third-party fan-control add-on because HP's standard fan interface rejects fan commands on that board. Wi-Fi, suspend, webcam, audio, display and battery life aren't described in these reports, so they are unknown.",
  reports=[("ujo (@ujo4eva) on X, 2026-11-03","https://x.com/ujo4eva/status/2117562261724123158",
   "\u201cOmarchy installed in 5m27s on a coursemate's HP Elitebook 840 G3 from 2016\u201d"),
   ("weltraumorgel67 (@dlTorrero67) on X, 2026-08-21","https://x.com/dlTorrero67/status/2090842988276552030",
   "\u201cInstalled Omarchy 4 on a five years old HP Elitebook 840 G4. The system feels / reacts 3 to 4 times faster than W11. No fan, no noise - GREAT!\u201d"),
   ("wastemobile (@wastemobile) on X, 2026-09-06","https://x.com/wastemobile/status/2096480327703425323",
   "Chinese post about a used HP EliteBook 840 G7 (10th-gen i7, 6 cores/12 threads, 32GB RAM): Windows 11 felt a bit sluggish, and after switching to Omarchy it is \u201cfast enough to take off\u201d; it has a traditional power adapter but can also charge over USB-C, and the fingerprint reader worked automatically (translation)"),
   ("u/rutxer on r/omarchy, 2026-08-28","https://www.reddit.com/r/omarchy/comments/1w0z3b7/omarchy_lte_modem_it_works/",
   "\u201cI got it working nicely on a G7 Elitebook 840\u201d (excerpt; the post is mainly about LTE on his other laptop, an HP Dragonfly G3)"),
   ("M Andersson (@mewset) on X, 2026-11-15","https://x.com/mewset/status/2121950791389036821",
   "\u201cPicked up a used EliteBook 840 G8. Both the 32 GB RAM and the SSD come from my old Dell\u2026 Same Omarchy install, 442 days and counting =)\u201d (excerpt)"),
   ("Equivalent (@equivalent8) on X, 2026-11-08","https://x.com/equivalent8/status/2119551354611933687",
   "\u201cI have a 14 in. HP Elitebook (840) and 15.6 in. HP Elitebook (850) . @omarchy is great on both \U0001F44D. But the tiling window experience on a widescreen display is soooo much more pleasant.\u201d (excerpt; generation not stated)"),
   ("MillennialJim (@jimtatarakis) on X, 2026-08-22","https://x.com/jimtatarakis/status/2091235811538964709",
   "\u201cget reckt with my install speed lol stock elitebook 840\u201d (generation not stated; install time is in the attached photo)"),
   ("HeinrichII on omacom/omarchy-pkgs GitHub issue #2833, 2026-11-15 (context)","https://github.com/omacom/omarchy-pkgs/issues/2833",
   "Open issue: the fingerprint reader in HP's G6 business laptops (\u201cEliteBook 745/840/x360 1040 G6\u2026\u201d), USB 06cb:00b7, \u201chas no driver in libfprint\u201d; on current Omarchy enrollment fails with \u201cNoSuchDevice: No devices available\u201d. The reporter got an unmerged upstream libfprint driver working on an EliteBook 745 G6 on Omarchy 4.5, including after suspend/resume (excerpt/paraphrase)"),
   ("Hotoke62/hpfan on GitHub, created 2026-11-14 (third-party, context)","https://github.com/Hotoke62/hpfan",
   "Third-party Omarchy fan monitor/controller \u201cdeveloped on an HP EliteBook 840 G4\u201d (board 828C, i5-7300U, Arch Linux with Omarchy). Its README says the BIOS rejects both of the Linux hp_wmi driver's fan commands on that machine, so it uses the BIOS's own ACPI methods instead. Not part of Omarchy itself (paraphrase)")]),
dict(slug="lenovo-yoga",name="Lenovo Yoga (Intel/x86 models: Yoga 2 Pro, 2014 Yoga, Yoga 9 and others)",distro="Omarchy (version not stated by these owners)",overall="Works (Wi-Fi drops for one owner)",
  wifi="Mixed (one owner's Wi-Fi keeps cutting out)",suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="Lenovo's Yoga line covers many different laptops, so treat this as a family page: check the exact model in each report. Owners of older Intel Yogas say Omarchy runs well. One runs it on a 2014 Lenovo Yoga as a travel laptop and says it is \u201cpretty crazy how well it runs\u201d; another revived a 12-year-old Yoga 2 Pro with a new battery and a USB stick and calls Omarchy fast on old hardware (he set it up as his 9-year-old's coding machine). A Yoga 9 owner runs Omarchy on it and prefers keyboard-driven work to the touchscreen. The one problem report: an owner whose Yoga model isn't stated says the Wi-Fi keeps cutting out and has been surprisingly hard to fix. An older, now-closed Omarchy issue from another Yoga owner described Wi-Fi staying powered off after suspend; that reporter fixed it with a sleep hook that stops networking and reloads the Intel iwlwifi driver. Omarchy's own installer includes one Yoga-specific fix, a sound setting so both speakers and the bass work on the Yoga Pro 7 14IAH10. Snapdragon (ARM) Yogas such as the Yoga Slim 7x are a different case: one owner on Omarchy 4.5 says some things don't work yet. Suspend, webcam, audio on other models, display and battery life aren't described in these reports, so they are unknown.",
  reports=[("Jacob (@Burgess_33) on X, 2026-11-06","https://x.com/Burgess_33/status/2118766610865680714",
   "\u201cBeen running Omarchy on a 2014 Lenovo Yoga as a travel laptop. Its pretty crazy how well it runs \U0001F606\u201d"),
   ("Shinghi (@ShinghiD) on X, 2026-11-12","https://x.com/ShinghiD/status/2120681070291292392",
   "\u201cOld Lenovo Yoga 2 Pro, dead battery. A new battery and a USB stick later, it runs Omarchy\u2026 Fast on old hardware, and nothing on it he does not need.\u201d (excerpt)"),
   ("grovr (@grovr_au) on X, 2026-10-29","https://x.com/grovr_au/status/2115683280456667404",
   "\u201cI have a Lenovo Yoga 9 with a touchscreen\u2026 I run Omarchy on it now, and keyboard-driven workflows are much faster for me.\u201d (excerpt)"),
   ("Brett Peary (@brettpeary) on X, 2026-11-18","https://x.com/brettpeary/status/2123110289797153261",
   "\u201cI have a Lenovo yoga with Omarchy. The damn Wi-Fi keeps cutting out. I need to fix that first. It\u2019s been surprisingly hard to fix.\u201d (excerpt; model not stated)"),
   ("Prajwal-Prathiksh on omacom/omarchy GitHub issue #1336, closed 2025-09-01 (context)","https://github.com/omacom/omarchy/issues/1336",
   "Issue \u201cWifi - Powered Off After Suspend (FIXED)\u201d: on the reporter's Lenovo Yoga, Wi-Fi stayed powered off after suspend until a full restart; a system-sleep script that stops NetworkManager and wpa_supplicant and unloads/reloads iwlwifi fixed it (paraphrase; Yoga model not stated)"),
   ("Omarchy installer source, install/hardware/lenovo/fix-yoga-pro7-bass-speakers.sh (context)","https://github.com/omacom/omarchy/blob/quattro/install/hardware/lenovo/fix-yoga-pro7-bass-speakers.sh",
   "Script comment: on the Yoga Pro 7 14IAH10, \u201cWithout this quirk, only one speaker works and bass output is missing\u201d; the installer applies an ALC287 pin setting on that model automatically"),
   ("Jesse L. Zamora (@xtremekforever) on X, 2026-11-06 (Snapdragon/ARM model)","https://x.com/xtremekforever/status/2118530013112807749",
   "\u201cmy Lenovo Yoga Slim 7. Loaded up Omarchy 4.5 and noticed some things not working\u201d (excerpt; posted in a Snapdragon thread, so this is the ARM Yoga Slim 7x, not an Intel Yoga)")]),
dict(slug="hp-elitebook-830",name="HP EliteBook 830 (G6, G8 and x360 830 G10 reports)",distro="Omarchy (version not stated by these owners)",overall="Works (fingerprint fix on G8)",
  wifi=U,suspend=U,camera=U,audio=U,display="Mixed (external monitor loses signal after idle or USB-C replug on one x360 830 G10)",battery="One G6 owner says it lasts hours (about an hour on Windows)",
  summary="HP's 13.3-inch EliteBook 830 is a common refurbished business laptop, and the owners who posted about it say Omarchy runs well. An 830 G6 owner (8th-gen Core i5, 16GB RAM) says that on Windows the battery died in about an hour, while on Omarchy it \u201cgoes for hours and doesn't go below 50%\u201d and apps perform like new. An 830 G8 owner installed Omarchy first thing on a refurbished unit; the fingerprint reader didn't work at first, and he had an AI coding agent work on it for about an hour, after which the reader worked (he doesn't say what the fix was, so expect to do some work yourself). A convertible x360 830 G10 owner reports one problem: the external monitor shows \u201cNo signal\u201d after idle or after unplugging and replugging USB-C; switching to another console and back restores it, but it keeps coming back, and updating Aquamarine (Hyprland's display backend) didn't fix it. Another 830 G8 owner tried Omarchy and went back to Ubuntu because he didn't like the tiling window manager, not because of a hardware problem. Wi-Fi, suspend, webcam, audio and the built-in display aren't described in these reports, so they are unknown.",
  reports=[("Mike Coville (@mcoville) on X, 2026-08-20","https://x.com/mcoville/status/2090228135098826942",
   "\u201cI put @OmarchyLinux on a 8 year old HP Elitebook 830 G6 with an i5-8 processor and 16gb of ram. Battery was dying in about an hour of use with Windows, Omarchy goes for hours and doesn't go below 50%. Apps performs like new as well.\u201d"),
   ("The Average Kiwi (@JDWang11) on X, 2026-09-09","https://x.com/JDWang11/status/2097509356573175959",
   "\u201cBought a refurb Dell Elitebook 830 G8 first thing I did was install Omarchy\u2026 The fingerprint reader wouldn't work so I opened @OpenAI codex and asked it to fix it for me. It worked away for an hour or so and now I have a working fingerprint reader.\u201d (excerpt; he wrote \u201cDell\u201d, but the EliteBook 830 G8 is an HP model)"),
   ("The Average Kiwi (@JDWang11) on X, 2026-09-13 (same owner)","https://x.com/JDWang11/status/2098928283824078906",
   "\u201cI even had codex write a driver for the fingerprint reader on my laptop because it wasn't working under Omarchy.\u201d (excerpt)"),
   ("information inu (@iveyzen) on X, 2026-10-18","https://x.com/iveyzen/status/2111720471637147841",
   "\u201cmy HP Elite x360 830 G10 running Omarchy loses its external display after idle or USB-C unplug/replug. The monitor shows \u201cNo signal.\u201d Ctrl+Alt+F3 \u2192 Ctrl+Alt+F1 restores it, but it recurs. Aquamarine 0.15.1 didn\u2019t fix it.\u201d (excerpt; no fix reported in the thread)"),
   ("\u7897 (@tcdwww) on X, 2026-10-19 (context)","https://x.com/tcdwww/status/2112244382095294693",
   "Chinese post, quoting his own earlier post about installing Omarchy on his HP EliteBook 830 G8 (https://x.com/tcdwww/status/2112224825800589400): he is going back to Ubuntu because GNOME suits him and he likes Linux itself rather than Omarchy's approach; in replies he says the tiling window manager's behaviour fought his habits. No hardware problems mentioned (translation/paraphrase)")]),
dict(slug="hp-elitebook-860-850",name="HP EliteBook 860 G9 and 850 (15-16 inch)",distro="Omarchy (3.x then Omarchy 4 for the 860 G9 owner; version not stated for the 850)",overall="Works",
  wifi="Works out of the box (860 G9)",suspend=U,camera=U,audio=U,display="Mixed (one dual-monitor USB-C glitch after scaling changes, fixed)",battery=U,
  summary="HP's larger EliteBooks (the 15.6-inch 850 and 16-inch 860) turn up cheap on the used market, and the two owners we found say Omarchy runs well on them. A used 860 G9 owner says getting into the BIOS to turn off Secure Boot took longer than installing Omarchy from USB, and Wi-Fi and the other drivers worked out of the box. He went back to Windows 11 for a while because he was struggling with Hyprland's tiling window manager, and found Windows harder to set up (he had to fetch Wi-Fi drivers by hand). When he reinstalled with Omarchy 4 it took under two minutes, and the fingerprint reader now works out of the box. He had one problem with a USB-C monitor in a dual-monitor setup, which he thinks came from changing screen scaling several times; his AI agent fixed it in about a minute and a half (he doesn't say what the fix was). A second owner says Omarchy is great on both his 14-inch EliteBook 840 and his 15.6-inch 850 and prefers the wider screen for tiling; he doesn't give the 850's generation. Suspend, webcam, audio and battery life aren't described in these reports, so they are unknown.",
  reports=[("chaos of data (@datachaos) on X, 2026-08-31","https://x.com/datachaos/status/2094311449846067419",
   "\u201cRecently picked up a used HP EliteBook 860 G9 and put Omarchy (maybe 3.8?) on, it took me more time stuffing around in the BIOS figuring out how to disable secure boot etc than it did installing Omarchy from USB. All drivers for WiFi etc worked out of the box\u2026 Decided to give Omarchy 4 Quattro another go last week and installed in under 2 mins and was impressed the fingerprint reader works out of the box now as well.\u201d (excerpt; he also mentions a USB-C dual-monitor issue his agent fixed, likely caused by changing screen scaling)"),
   ("Equivalent (@equivalent8) on X, 2026-11-08","https://x.com/equivalent8/status/2119551354611933687",
   "\u201cI have a 14 in. HP Elitebook (840) and 15.6 in. HP Elitebook (850) . @omarchy  is great on both \U0001F44D. But the tiling window experience on a widescreen display is soooo much more pleasant.\u201d (excerpt; 850 generation not stated)")]),
dict(slug="lenovo-thinkpad-x13",name="Lenovo ThinkPad X13 (Gen 1 Intel/AMD and Gen 6 AMD reports)",distro="Omarchy (4.5 and Omarchy 3 for two owners; version not stated by the others)",overall="Works",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery="Good (Gen 1 Intel and Gen 6 AMD owners)",
  summary="The 13-inch ThinkPad X13 is one of the most common cheap Omarchy machines: refurbished first-generation units go for a few hundred dollars, and it is the laptop DHH (Omarchy's creator) bought with Omarchy preinstalled from a reseller, saying he was in Omarchy less than two minutes after unwrapping it and that it \"runs great\". Owners of the 2020 Gen 1 (AMD Ryzen and Intel i5 versions) report fast installs (28 seconds on Omarchy 4.5 for one, about 3 minutes for another) and say it works well, including on 8 GB of RAM. One Gen 1 Intel owner who paid about $250 refurbished praises the battery life, quiet fans and keyboard; his only complaint was the Files app opening partly off-screen. One Gen 1 AMD owner on Omarchy 3 with 8 GB says it was very usable but that Omarchy 3's forced high-performance mode overheated the machine badly until he noticed. A newer X13 Gen 6 AMD owner (Ryzen AI 5 PRO 340, 32 GB) says battery life feels about the same as his M4 Max MacBook Pro and calls it great value. None of these owners describe Wi-Fi, suspend, the webcam, audio or external displays, so those are unknown.",
  reports=[("DHH (@dhh) on X, 2026-08-27","https://x.com/dhh/status/2092984409410462117",
   "\u201cI just bought my first computer with Omarchy preinstalled \u2026 I was in Omarchy in less than two minutes from unwrapping. It's just a humble Thinkpad X13, but runs great.\u201d (excerpt; generation not stated)"),
   ("Isa\u00edas Pi\u00f1a (@isaiaspina) on X, 2026-11-05","https://x.com/isaiaspina/status/2118370452632723565",
   "\u201cUnreal! @omarchy 4.5 took just 28 seconds to install on my 2020 ThinkPad X13 Gen 1 (AMD)\u201d"),
   ("Flickry (@Flickory) on X, 2026-09-11 and 2026-10-10","https://x.com/Flickory/status/2109016145663504829",
   "\u201cPros : good battery life and quiet fans ( ThinkPad X13 Gen1 ), great keyboard, decent screen. Cons : why tf did the Files app open with significant parts hidden by the menu bar and below the bottom edge of the screen\u201d (excerpt; in an earlier post he says it is a Gen 1 with an i5, 16 GB RAM, about $250 refurbished)"),
   ("Howaboua (@Howaboua) on X, 2026-08-31","https://x.com/Howaboua/status/2094384610918502531",
   "\u201cI had Omarchy 3 on a Thinkpad X13 AMD Gen1 with 8gigs of ram (2020). Very usable. I did need some extensions for putting chrome tabs to sleep, and Oma3 forcing high performance was overheating the machine heavily\u201d (excerpt)"),
   ("ghostnshells (@ghostnshells) on X, 2026-08-04","https://x.com/ghostnshells/status/2084460932206301349",
   "\u201cTook 3 minutes to install Omarchy on an old ThinkPad X13! \u2026 it's been a very smooth experience so far.\u201d (excerpt; generation not stated)"),
   ("iCooLER (@kinomanim) on X, 2026-05-05","https://x.com/kinomanim/status/2051701811392762344",
   "\u201ci installed omarchy on thinkpad x13 gen1 with 8gb of ram. it's works great!\u201d"),
   ("ImL1s (@iml1s) on X, 2026-09-25 (Chinese, our translation)","https://x.com/iml1s/status/2103490886835515590",
   "Bought an X13 Gen 6 AMD and installed Omarchy; specs Ryzen AI 5 PRO 340 / 32 GB / 54.7 Wh. Under 1 kg, battery life feels about the same as his M4 Max MacBook Pro when out, and he calls it great value at 34k TWD. (paraphrased translation)")]),
dict(slug="asus-vivobook-s",name="ASUS Vivobook S (x86 models: S 14 Intel Lunar Lake, S 15, S 16 M3607HA reports)",distro="Omarchy (version not stated by these owners)",overall="Works (sleep fix on S 14)",
  wifi=U,suspend="Works after fix (S 14 Lunar Lake owner: a UGREEN USB-C hub was blocking deep sleep, among other things)",camera=U,audio=U,display=U,battery=U,
  summary="The Vivobook S name covers several laptops, so treat this as a family page: check the exact model in each report. Three owners say they run Omarchy, and none of them state the version. One grabbed an ASUS Vivobook S 16 (model M3607HA), like $1100 CAD, with an AMD Ryzen 7 260, Radeon 780M, 32 GB RAM, a 1 TB SSD, a 16-inch 1920\u00d71200 display at 144 Hz and Realtek Wi-Fi 6; first boot was Omarchy, and they call it an absolute beast. They list Realtek Wi-Fi 6 in the specs but don't say how Wi-Fi behaves, so Wi-Fi stays unknown. An S 14 owner with Intel Lunar Lake says they fixed deep sleep after installing Omarchy; a UGREEN USB-C hub was preventing it, among other things. An S 15 owner says Omarchy works fine for them. Camera, audio, display, battery and Wi-Fi aren't described beyond that spec list, so they are unknown.",
  reports=[("fawdchucker (@fawdchucker) on X, 2026-12-01","https://x.com/fawdchucker/status/2127772553402102181",
   "\u201cI grabbed an ASUS Vivobook S 16 (model M3607HA) Like $1100 CAD / AMD Ryzen 7 260 / Radeon 780M / 32 GB RAM / 1 TB SSD / 16\" 1920\u00d71200 display at 144 Hz / Realtek Wi-Fi 6 / First boot was Omarchy, and it's an absolute beast.\u201d"),
   ("Pedro Brown (@phsbrown) on X, 2026-11-30","https://x.com/phsbrown/status/2127359524843475316",
   "\u201ci fixed deep sleep in my asus vivobook s14 with intel lunar lake after installing omarchy. turns out it was a ugreen usb-c hub that was preventing it among other things.\u201d"),
   ("PARMJEET Mishra (@iamparmjeet) on X, 2026-11-27","https://x.com/iamparmjeet/status/2126345595480895979",
   "\u201ci am using omarchy with asus vivobook s15 laptop. it works fine for me.\u201d (excerpt)")]),
dict(slug="hp-omnibook-16",name="HP OmniBook 16 (16-inch; generation not stated)",distro="Omarchy",overall="Works (minor fix)",
  wifi=U,suspend=U,camera=U,audio="Did not work at first (new hardware); fixed by Omarchy's AI agent via opencode, per owner",display=U,battery=U,
  summary="One owner reports running Omarchy on an HP OmniBook 16-inch. Audio did not work at first because the machine was so new; they ran the AI agent with opencode and it fixed it. The model generation isn't stated, and they don't mention Wi-Fi, suspend, the camera, the display or battery, so those are unknown.",
  reports=[("Paul (@_paulhulford) on X, 2026-12-01","https://x.com/_paulhulford/status/2127893877201776834",
   "\u201c@mattmedeiros @cap @omarchy I'm running Omarchy on my Omnibook 16inch. When I first installed Omarchy the audio did not work due to the machine so being new. I ran the ai agent with open code and it fixed it for me! Omarchy is really unique and lightweight\u201d")]),
dict(slug="asus-rog-flow-z13-gz302ea",name="ASUS ROG Flow Z13 (GZ302EA, 2025, Ryzen AI MAX+ 395, 2-in-1 tablet)",distro="Omarchy (4.5.0 for one owner; 4.5 for another; version not stated by the third)",overall="Works (minor fix)",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="Three owners report Omarchy on an ASUS ROG Flow Z13, a detachable 2-in-1 tablet. The detailed report is a setup guide for the 2025 GZ302EA (Ryzen AI MAX+ 395, Radeon 8060S): a working install checked on 15 November 2026, on Omarchy 4.5.0, kernel 7.2.15-1-omarchy, BIOS GZ302EA.311, on a 128 GB unified-memory machine. The guide says Omarchy already takes care of the keyboard, the touchpad, and the usual ROG pieces during installation. The folio keyboard has to be attached when you power the machine on, because the disk-unlock password is typed before the desktop starts. The extra work described is a disk check, a graphics-memory tweak for local models, and installing ROCm, which the guide says could see the GPU on that machine. The hardware table lists Wi-Fi as a MediaTek MT7925 (Wi-Fi 7) chip and does not say whether Wi-Fi works, so Wi-Fi stays unknown. A second owner, on Omarchy 4.5, says the ELAN power-button fingerprint reader was using a swipe driver instead of a press driver; they wrote a fix, and enrollment and verification now pass on their sensor. A third owner says their daily-driver laptop is an ASUS Z13 with 64 GB of RAM running Omarchy, that they have never been happier, and that they moved off NixOS; they don't name the generation or the Omarchy version, so this may not be the same GZ302EA. Suspend, the camera, audio, the display and battery life aren't described, so those are unknown.",
  reports=[("wntrmute (@wntrmutedev) on X, 2026-10-13","https://x.com/wntrmutedev/status/2109922565171089620",
   "\u201cMy daily driver laptop (an ASUS Z13 with 64GB of RAM_ runs @omarchy and I've never been happier. Moved off NIxOS for this. The best part? The community.\u201d (generation not stated; quoted as posted, including \u201cRAM_\u201d and \u201cNIxOS\u201d)"),
   ("Hani Bidabad (@ha_anzu) on X, 2026-11-08","https://x.com/ha_anzu/status/2119354801687552282",
   "\u201cHey @dhh, I Vibed the fix for Omarchy 4.5 fingerprint for the ROG Flow Z13. Its ELAN power-button reader was using a swipe driver instead of a press driver. Enrollment and verification now pass on my sensor.\u201d (links https://github.com/omacom/omarchy-pkgs/pull/2329)"),
   ("Mike Gannotti (@MichaelGannotti) on X, 2026-11-17","https://x.com/MichaelGannotti/status/2122681612986945968",
   "\u201cI have had a number of folks ask me about setting up Omarchy Linux on my new @AIatAMD Strix Halo laptop to run local inference. Here you go\u201d and \u201c@omarchy Linux on the @ASUS ROG Flow Z13 (GZ302EA)\u201d (links https://github.com/smfworks/ROG-Flow-Z13-GZ302EA-Omarchy). The guide: \u201cbased on a working install that was checked on 15 November 2026\u201d on the 2025 GZ302EA with the Ryzen AI MAX+ 395 and Radeon 8060S. Its hardware table lists BIOS GZ302EA.311, 128 GB unified memory, Wi-Fi MediaTek MT7925 (Wi-Fi 7), Omarchy 4.5.0, kernel 7.2.15-1-omarchy. \u201cOmarchy already takes care of the keyboard, the touchpad, and the usual ROG pieces during installation. The extra work on this computer was a disk check, a graphics-memory tweak for local models, and installing ROCm (AMD's compute software).\u201d Folio keyboard: \u201cThe folio keyboard attached when you power the machine on. You type the disk password before the desktop starts, so the keyboard has to be there from the beginning.\u201d \u201cOn the reference machine, ROCm was installed and could see the GPU.\u201d The guide does not say whether Wi-Fi, suspend, the camera, audio, the display or battery life work."),
   ("Mike Gannotti (@MichaelGannotti) on X, 2026-12-02","https://x.com/MichaelGannotti/status/2128171102203695576",
   "\u201cSet up Omarchy Linux the ASUS ROG Flow Z13\u201d (same owner; links the same guide, https://github.com/smfworks/ROG-Flow-Z13-GZ302EA-Omarchy)")]),
dict(slug="razer-blade-18-2023",name="Razer Blade 18 (2023)",distro="Omarchy",overall="Works (needs fixes)",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="One owner says he has run Omarchy on his Razer Blade 18 (2023) since around March 2026 and calls it \u201ca beast of a laptop,\u201d but mentions fixes he found along the way without listing them. Component-level details (Wi-Fi, suspend, camera, audio, display, battery) haven't been reported yet.",
  reports=[("Jackman3005 on X, 2026-12-03","https://x.com/Jackman3005/status/2128630683379569069",
   "\u201cI've been rocking the Razer Blade 18\" 2023 on Omarchy since I think March this year. Happy to help with what I've found fixes things\u2026 It's a beast of a laptop for sure!\u201d (excerpt)")]),
dict(slug="macbook-pro-13-2020-intel",name="Apple MacBook Pro 13\" (2020, Intel, MacBookPro16,2)",distro="Omarchy (version not stated)",overall="Works (minor fix)",
  wifi="Needed fix (T2 Wi-Fi driver had to be installed from the terminal)",suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="One owner installed Omarchy on his son's 2020 MacBook Pro, model identifier MacBookPro16,2 (the 13-inch Intel model with four Thunderbolt ports and a T2 chip). Wi-Fi needed a fix: the T2 Wi-Fi driver had to be installed from the terminal. Suspend, camera, audio, display and battery are still unreported.",
  reports=[("@jpgehrig on X, 2026-12-05","https://x.com/jpgehrig/status/2129282730508837293",
   "\u201cInstalled @omarchy on my son's MacBook Pro 16,2 (2020). We had some terminal fun getting the t2 wifi driver installed. Now it's dinner time, and guess who is too busy hacking. That's the Omarchy vibe !!!\u201d")]),
 dict(slug="asus-zenbook-a16-ux3607oa",name="ASUS Zenbook A16 UX3607OA (Snapdragon X2)",distro="Omarchy 4.6 (ARM64)",overall="Works (suspend issue)",
  wifi=U,suspend="Lid-close suspend works; menu suspend (Super+Space) keeps waking until battery dies for this owner",camera="Webcam and IR camera/illuminator work; IR face unlock possible via owner's guide (Himax HM1092)",audio="Audio and mic work",display="OLED screen reported beautiful",battery=U,
  summary="One owner on X installed Omarchy 4.6 (ARM64) on this Snapdragon X2 Zenbook and says most things work: audio, mic, webcam, IR camera and USB. Suspend from the menu keeps waking the laptop; lid-close suspend is his workaround. Wi-Fi and battery life are unreported. He also runs a local Qwen 35B model on its 48 GB of RAM.",
  reports=[("@JLuethe on X, 2026-12-06","https://x.com/JLuethe/status/2129486970862838144",
   "\u201cWindows was fun for a few minutes, then I installed Omarchy 4.6. The OLED screen is beautiful, Everything on this Snapdragon machine seems to work: audio, mic, web cam, infrared cam, USB.\u201d"),
   ("@JLuethe on X, 2026-12-07","https://x.com/JLuethe/status/2129746536880070689",
   "\u201cI got one of these yesterday, 16 second Omarchy 4.6 install, Most things work very well. I have to tinker with suspend though\u2026 When I use Super space - Suspend the laptop continuously wakes up till the battery is dead.\u201d"),
   ("@JLuethe on X, 2026-12-07 (IR face unlock guide)","https://x.com/JLuethe/status/2129775650840207587",
   "\u201cFor anyone with an ASUS Zenbook A16 UX3607OA running Omarchy 4.6 [ARM64], here is a guide for using the Himax HM1092 sensor for Infrared face unlock.\u201d")]),
 dict(slug="asus-zenbook-a14-snapdragon",name="ASUS Zenbook A14 UX3407 (Snapdragon X / X2 Elite)",distro="Omarchy (ARM64)",overall="Works (sleep needs tuning)",
  wifi=U,suspend="No deep sleep in firmware; out of the box one X2 Elite owner says it would not sleep at all, s2idle works after tuning (mem_sleep_default=s2idle). Another owner reports ~0.8 W sleep / ~2 days idle after disabling the qcom_iris video decoder",camera=U,audio=U,display="OLED screen praised (X1 model)",battery="Owners report very long battery life (\"INSANE\", \"all-day machine\")",
  summary="Several owners on X run Omarchy on ASUS's Snapdragon Zenbook A14 and are enthusiastic: DHH calls the X1 model sublime on Omarchy, with a great OLED screen, keyboard and battery life, and other owners say the install went flawlessly or that it runs great. Sleep is the main rough edge: the firmware has no deep sleep, and two X2 Elite owners report having to tune s2idle (one says it would not sleep at all out of the box). One owner is also working on a display-off-at-boot issue with LUKS encryption. Wi-Fi, audio and camera are unreported.",
  reports=[("DHH (@dhh) on X, 2026-12-06","https://x.com/dhh/status/2129490478382948837",
   "\u201cI've been using my @Asus Zenbook A14 X1 a lot this week\u2026 But on Omarchy? It's sublime! OLED screen! Super responsive. Great keyboard. INSANE battery life. $599 for 16GB!!\u201d (excerpt)"),
   ("@rdavenpo on X, 2026-12-07","https://x.com/rdavenpo/status/2129826001458807147",
   "\u201cI've got the Zenbook A14 Snapdragon X2 Elite running Omarchy pretty great. It's an all-day machine\u2026 Working on sleep optimization (now down to 0.8w sleep) and a LUKS display off at boot issue. Honestly not a big deal - totally awesome as-is!\u201d (excerpt)"),
   ("@rdavenpo on X, 2026-12-07 (sleep tuning)","https://x.com/rdavenpo/status/2130013698257264971",
   "\u201cThe firmware doesn't support deep sleep, but s2idle can achieve very low suspend wattage\u2026 I used kernel param \"mem_sleep_default=s2idle\"\u2026 disable the non-working video decoder (qcom_iris)\u2026 Unfortunately pci & wifi don't sleep yet\u201d (excerpt)"),
   ("@wildlandwheels on X, 2026-12-07","https://x.com/wildlandwheels/status/2129978475465355405",
   "\u201cOut of the box with omarchy my x2e A14 would not sleep at all, would have to restart. Got to the point where s2idle is working but still no deep sleep.\u201d"),
   ("@EdiVieira9 on X, 2026-12-07","https://x.com/EdiVieira9/status/2130077653470425565",
   "\u201cInstalled Omarchy today on my 2025 Asus A14 (Snapdragon)\u2026 I was a little nervous about this one, but it went flawlessly.\u201d (excerpt)")]),
 dict(slug="dell-latitude-5285",name="Dell Latitude 5285 (2017, 12.3\" 2-in-1 detachable)",distro="Omarchy (version not stated)",overall="Works (few details)",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="One owner on X had an old Dell Latitude 5285 (2017, 12.3-inch 2-in-1 detachable; Intel Core i5-7300U, 8 GB RAM). Windows had stalled on updates past Windows 10, so they installed Omarchy (version not stated). The install took about 8 minutes, and they say it \u201cruns pretty snappy.\u201d They don't mention any specific hardware, so Wi-Fi, suspend, camera, audio, the display and touchscreen, the pen and battery are all still unreported.",
  reports=[("@iliaa on X, 2026-12-08","https://x.com/iliaa/status/2130445821556449405",
   "\u201cHad an old Dell Latitude 5285, Windows refused to update past Win10 and just stalled on updates... Threw in the towel, installed Omarchy, took all of 8 minutes on really old machine (i5-7300U w/8gb of ram). It runs pretty snappy, wow, back from the dead... thanks @dhh\u201d")]),
 dict(slug="lg-gram-16",name="LG Gram (16-inch; 16Z90R and other Intel models)",distro="Omarchy (version not stated; one owner on a pre-4.5 release)",overall="Works",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="The LG Gram name covers more than one laptop, so treat this as a family page: the reports name different machines. One owner installed Omarchy on a 2024 LG gram 16 with 16GB of RAM, says both it and a 2008 MacBook Air work great from the get go, and uses the LG as a daily driver. In that same post, the Wi-Fi card that Linux had never recognized, and that worked the first time with Omarchy, is the MacBook's. A second owner converted an LG Gram that had run OpenMandriva since April 2025, says Omarchy installed super fast, and felt at home within a few minutes; a later reply identifies that laptop as an LG GRAM 16z90r. A third owner reports a blazing fast install on an LG Gram with an Intel Evo i7, and does not state the generation or the screen size. A fourth runs tiling-first on an LG Gram and has not upgraded to Omarchy 4.5, so that machine is on a pre-4.5 release, and the model is not stated. Generations differ. No owner describes Wi-Fi, suspend, the camera, audio, the display or battery on an LG Gram, so those are unknown.",
  reports=[("AlphaOM3G1 (@AlphaOM3G1) on X, 2026-10-18","https://x.com/AlphaOM3G1/status/2111726268349661563",
   "\u201c@OmarchyUpdates installed on 2 machines here : 2008 Macbook Air 4GB Ram and 2024 LG gram 16\" 16GB RAM. both work great from the get go. Normally the macbook wifi card was never recognized in linux, but worked first time with Omarchy. Macbook is my always on AI server, LG daily driver.\u201d (the Wi-Fi remark is about the MacBook)"),
   ("Vraj (@paleknight) on X, 2026-11-08","https://x.com/paleknight/status/2119337717805039722",
   "\u201comarchy 4.5 adds floating workspaces with a dock. Super+L cycles any workspace between tiling, scrolling, and floating i run tiling-first on the LG Gram and haven't upgraded yet.\u201d (excerpt; model not stated)"),
   ("Sledge Hammer (@Sledge_Hammer45) on X, 2026-11-26","https://x.com/Sledge_Hammer45/status/2126004629616144761",
   "\u201c@dhh @omarchy just a blazing fast install of Omarchy on another laptop I just acquired an LG Gram with and intel evo i7. Great work!!! I\u2019m so proud to be apart of this community with DHH so actively involved. Omarchy for Life!\u201d (generation and size not stated)"),
   ("Aldo (@aldozampatti) on X, 2026-11-30","https://x.com/aldozampatti/status/2127273940804329762",
   "\u201cWhat a better B-day present to myself than converting my LG Gram that Iove to Omarchy. It rocked OpenMandriva since April 2025 but now it's time to modernize it. Installed super fast, configured Claude, made a list in Claude of how I want it to run (gestures, shortcuts, sizes, etc) and a few minutes later I feel 100% at home already!.\u201d"),
   ("Aldo (@aldozampatti) on X, 2026-12-03 (Spanish; model identification only)","https://x.com/aldozampatti/status/2128309009539113265",
   "\u201cLa m\u00eda tiene white (esta es mi LG GRAM 16z90r que amo!), pero la anterior con RGB siempre us\u00e9 con just white\u201d (identifies this owner's machine as an LG GRAM 16z90r; this reply gives no Omarchy hardware result)")]),
 dict(slug="xiaomi-mi-notebook-pro-2017",name="Xiaomi Mi Notebook Pro (2017, TM1701)",distro="Omarchy 4.6.1",overall="Works",
  wifi="Works",suspend=U,camera="Works",audio="Works (speakers and mic)",display="Works",battery=U,
  summary="One owner on X says a 2017 Xiaomi Mi Notebook Pro (TM1701) runs Omarchy 4.6.1 nine years on. Everything they tested worked: Wi-Fi, Bluetooth, the webcam, the mic, the speakers, the display, and every key on the keyboard. They also say it ran a local 4B model with Ollama. Suspend and battery life are unreported, so those stay unknown.",
  reports=[("@gda_labs on X, 2026-12-10","https://x.com/gda_labs/status/2131049439716676026",
   "“Nine years on, our 2017 Xiaomi Mi Notebook Pro (TM1701) runs @omarchy 4.6.1. Everything we tested worked: Wi-Fi, Bluetooth, webcam, mic, speakers, display, and every key on the keyboard. As a bonus, it even ran a local 4B model with Ollama.”")]),
 dict(slug="lenovo-legion-7a-15-ryzen-ai-max",name="Lenovo Legion 7a 15\" (Ryzen AI Max+ 392)",distro="Omarchy",overall="Works",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="One owner running Omarchy on a Legion 7a 15\" with the Ryzen AI Max+ 392 and 64GB of shared memory calls it awesome and says he's very happy with it. He didn't report on specific hardware like Wi-Fi, suspend or battery yet.",
  reports=[("Roman (@h0r0m4n) on X, 2026-12-08","https://x.com/h0r0m4n/status/2130289939233362279",
   "\u201cI'm running Omarchy on my Lenovo Legion 7a 15\" with the Ryzen AI Max+ 392 and 64GB of shared memory. It's awesome. I wish I had 128GB, but honestly, I'm super happy.\u201d")]),
 dict(slug="lenovo-thinkpad-t420",name="Lenovo ThinkPad T420",distro="Omarchy",overall="Works",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="One owner is learning Omarchy on an old ThinkPad T420 and says even the fingerprint reader works. He didn't report on Wi-Fi, suspend, camera, audio, display or battery yet.",
  reports=[("@MichaelDag on X, 2026-12-14","https://x.com/MichaelDag/status/2132542177138143657",
   "\u201cLearning @omarchy with old Thinkpad T420, even fingerprint works \U0001F440\u201d")]),
 dict(slug="lenovo-thinkpad-p1-gen-7",name="Lenovo ThinkPad P1 Gen 7",distro="Omarchy",overall="Works",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="One owner has moved almost entirely to Omarchy on this ThinkPad P1 Gen 7 and uses it for almost everything personally. No other hardware details were given, so Wi-Fi, suspend, camera, audio, display and battery are still unknown.",
  reports=[("@thedustinmore on X, 2026-12-16","https://x.com/thedustinmore/status/2133040242513072254",
   "\u201c@dhh Thanks so you I've transitioned almost entirely to Omarchy, using my Lenovo ThinkPad P1 Gen 7. I still occasionally use my MacBook and unfortunately I am stuck with Windows for work, but I use Omarchy for almost everything personally.\u201d")]),
 dict(slug="dell-xps-13-plus-9320",name="Dell XPS 13 Plus 9320 (2022)",distro="Omarchy",overall="Works",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery="Owner says weak (\"shame about the battery\")",
  summary="One owner on X enjoys a 2022 Dell XPS 13 Plus 9320 running Omarchy and says it is worth the struggle. The battery is the only complaint they mention. They didn't report on Wi-Fi, suspend, camera, audio or the display, so those stay unknown.",
  reports=[("@tcballard on X, 2026-12-16","https://x.com/tcballard/status/2133320711653441904",
   "\u201ccannot believe how much I enjoy using this machine now Dell XPS 13 Plus 9320 from 2022 running @omarchy \u2026 shame about the battery, but it\u2019s worth the struggle thank you @dhh \u270c\ufe0f\u201d")]),
 dict(slug="surface-laptop-go-1st-gen",name="Microsoft Surface Laptop Go (1st Gen, model 1943)",distro="Omarchy",overall="Works",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="One owner on X installed Omarchy on a 1st-generation Microsoft Surface Laptop Go (model 1943, Intel Core i5-1035G1, 16 GB RAM), replacing Windows 11, and reports three weeks later that they haven't looked back and it does everything they need. They didn't report on Wi-Fi, suspend, camera, audio, display or battery life, so those stay unknown.",
  reports=[("Ryan Fouts (@RyanFouts) on X, 2026-12-18","https://x.com/RyanFouts/status/2134119460193853815",
   "\u201c@dhh I was given a Microsoft Surface Laptop Go (1st generation, model 1943) with an Intel Core i5-1035G1 and 16 GB of RAM. Promptly removed the Windows 11 virus and installed Omarchy and haven't looked back. It's a great machine to do everything I need to.\u201d")]),
 dict(slug="dell-xps-15-9550",name="Dell XPS 15 9550 (2015)",distro="Omarchy",overall="Works (minor fix)",
  wifi="Needed fix (BIOS airplane-mode radio switch blocked Broadcom BCM43602 / brcmfmac until toggled via dell_laptop force_rfkill=1)",suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="One report on X (with a step-by-step write-up) covers installing Omarchy on a friend's Dell XPS 15 9550 (BIOS 01.00.07, 2015). Wi-Fi on the Broadcom BCM43602 (brcmfmac) card initially failed every scan because the Dell BIOS airplane-mode radio switch had Wi-Fi and Bluetooth hard-blocked invisibly to Linux; reloading dell_laptop with force_rfkill=1 exposed the dell-wifi hard block so it could be toggled off and on to fix Wi-Fi. Suspend, camera, audio, display, and battery life were not reported and stay unknown.",
  reports=[("Wiseman Umanah (@0xwisemanumanah) on X, 2026-12-20","https://x.com/0xwisemanumanah/status/2134438633738297572",
   "\u201cGot another friend onto it. We hit a Wi-Fi issue on his Dell XPS 15 9550, which turned out to be a hidden BIOS airplane-mode block, not the driver. Fixed it and wrote up every step here\u201d (excerpt)"),
   ("Wiseman Umanah write-up, 2026-12-19","https://techwhiz.hashnode.dev/fixing-wi-fi-on-a-dell-xps-15-9550-running-omarchy",
   "\u201cA friend\u2019s Dell XPS 15 9550 running Omarchy could not see a single Wi-Fi network\u2026 Reload dell_laptop with force_rfkill=1, look for dell-wifi as hard blocked, then toggle it off and on to clear it.\u201d (excerpt)")]),
 dict(slug="dell-precision-5570",name="Dell Precision 5570",distro="Omarchy / Ubuntu 26.04",overall="Works",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery="Owner reports 3\u20134h on Omarchy (up from ~1h max on Debian)",
  summary="One owner on X reports Omarchy runs great on a Dell Precision 5570, with battery life improving from about an hour max on Debian to 3\u20134 hours on Omarchy. Another owner reports running Ubuntu 26.04 on a Dell Precision 5570 (upgraded from its factory Linux install). Neither report covers Wi-Fi, suspend, camera, audio or display, so those stay unknown.",
  reports=[("RetroBreeze (@RetroBreezeYT) on X, 2026-12-20","https://x.com/RetroBreezeYT/status/2134767345079849098",
   "\u201cIt's great on my Dell Precision 5570 too! It went from about an hour max on Debian to 3-4 on Omarchy. Cheers!\u201d (in a thread about Omarchy battery life)"),
   ("Dee Zee (@DeeZee84547086) on X, 2026-11-27","https://x.com/DeeZee84547086/status/2126113458760658992",
   "\u201cDell offers Linux for many of its laptops, and I bought a few of those. Typing this on Dell Precision 5570, running Ubuntu 26.04, and upgrade from the original it came with.\u201d")]),
 dict(slug="macbook-pro-2019-intel",name="Apple MacBook Pro (2019, Intel T2)",distro="Omarchy",overall="Works (minor fixes)",
  wifi="Needed fix (several owners had to install or enable the Apple Wi-Fi driver manually)",suspend="Wakes, but one owner on Omarchy 4.6.0rc1-2 reports t2fanrd loses manual fan control after sleep until the service is restarted",camera=U,audio=U,display=U,battery="One owner reports 2–3h real-world use even with a new battery; another hit an 80% charge-limit bug after a kernel upgrade (BCLM to CHLS), fixed by resetting on the previous kernel",
  summary="Eight owners on X report Omarchy on 2019 Intel T2 MacBook Pros, including a 16-inch model and a 13-inch 2018/2019 machine with four Thunderbolt 3 ports. Several say it runs smoothly and faster than under macOS; one 16-inch owner calls it extremely smooth and says they can now run local LLMs at reasonable speed. Multiple owners had to set up Wi-Fi or the network driver by hand: one fetched the Wi-Fi driver manually from Apple, another spent about three hours enabling Wi-Fi after a 56-second install, and a third had trouble getting the network driver working before the rest of the system ran smoothly. One owner reports only 2–3 hours of real-world battery use even with a new battery. Another found the laptop refused to charge past 80% after a kernel upgrade switched from BCLM to CHLS and left the old hardware limit intact; booting the previous kernel and resetting the limit restored charging. Touch ID is not supported yet on the 13-inch 2018/2019 model. On Omarchy 4.6.0rc1-2, one owner reports that t2fanrd stays active after waking from sleep but both fans fall out of manual control until the service is restarted. Camera, audio and display remain unreported.",
  reports=[("Rickard Ranniger (@ranniger) on X, 2026-12-25","https://x.com/ranniger/status/2136476011923742753",
   "“I installed Omarchy on my intel macbook pro 2019 16”. Extremely smooth and it runs faster than ever. I can now suddenly run llm:s with reasonable speed as well.” (excerpt)"),
   ("Sergio Jr (@sergiopjr22) on X, 2026-12-25","https://x.com/sergiopjr22/status/2136449785788014663",
   "“I'm running Omarchy on a 13-inch MacBook Pro (2018/2019, four Thunderbolt 3 ports) with an Intel Core i7-8569U @ 4.70 GHz. Unfortunately, Touch ID isn't supported yet.” (excerpt)"),
   ("Rebelbanker (@Rebelbanker) on X, 2026-12-18","https://x.com/Rebelbanker/status/2133959932747632644",
   "“even with a new battery a 2019 Macbook Pro gets only 2-3 hours of real world use on Omarchy.” (excerpt)"),
   ("James Caudill (@jpcaudill) on X, 2026-12-18","https://x.com/jpcaudill/status/2133956886051320081",
   "“My 2019 T2 MacBook Pro running @omarchy refused to charge past 80%, even with the limit disabled. Turns out a kernel upgrade switched from BCLM to CHLS, leaving the old hardware limit intact. Booted the previous kernel, reset it, and now it’s charging again.” (excerpt)"),
   ("Advisor Infrastructure (@Be_The_Ultimate) on X, 2026-12-07","https://x.com/Be_The_Ultimate/status/2129776367256367358",
   "“Had a bit of an issue getting the network driver working on this 2019 MacBook Pro, but once I got that working, everything was smooth. System definitely faster than it was under MacOS!” (excerpt)"),
   ("@liuhongbao on X, 2026-11-27","https://x.com/liuhongbao/status/2126220500431192274",
   "“On my 2019 T2 MacBook Pro running Omarchy 4.6.0rc1-2, t2fanrd stays active after waking from sleep, but both fans fall out of manual control. Restarting the service restores control.” (excerpt)"),
   ("Josip Povreslo (@prov4) on X, 2026-11-10","https://x.com/prov4/status/2120298192218493137",
   "“installed omarchy on 2019. macbook pro - fresh new installation from usb stick - installation done in 56 sec, impressive, then it took me 3h to enable wifi :) but it works now” (excerpt)"),
   ("Fredrik Sudmann (@fsudmann) on X, 2026-11-09","https://x.com/fsudmann/status/2119899039017943379",
   "“Took a little while to get Omarchy running properly on my 2019 Macbook Pro, but got there in the end. For some reason, I had to get the wifi driver manually from Apple. Other than that, smooth as always.”")]),
 dict(slug="dell-g15-5510",name="Dell G15 5510 (2021)",distro="Omarchy",overall="Works",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="One owner on X reports Omarchy on a 2021 Dell G15 5510 runs better than anything they have had on it so far, including Windows 11, openSUSE and Pop!_OS. The report does not cover Wi-Fi, suspend, camera, audio, display or battery life, so those stay unknown.",
  reports=[("@jtrag on X, 2026-12-26","https://x.com/jtrag/status/2136860850078314857",
   "\u201c2021 Dell G15 5510 and it runs better than anything I've had on it so far, including Windows 11, openSUSE, and Pop OS. So much fun too! Omarchy is great!\u201d (reply to @OmarchyUpdates asking what people run Omarchy on)")]),
 dict(slug="dell-latitude-5320",name="Dell Latitude 5320 (touchscreen, Core i7 11th gen)",distro="Omarchy",overall="Works",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="One owner on X reports running Omarchy on a Dell Latitude 5320 touchscreen with a Core i7 (11th gen), 32 GB RAM and a 256 GB SSD. They call it a fancy little beast and say Omarchy made it look and feel like the best version of Windows XP, and that it even runs Windows and Android apps via WINE and Waydroid. They don't mention any issues. They also don't report on Wi-Fi, suspend, the camera, audio, the display or touchscreen behavior, or battery life, so those stay unknown.",
  reports=[("The Thrifty Dev (@TheThriftyDev) on X, 2026-12-27","https://x.com/TheThriftyDev/status/2137116391413027002",
   "\u201cI'm running Omarchy on a Dell Latitude 5320, touchscreen, Core i7 (11th gen), 32 GB RAM, 256 GB SSD. Fancy little beast, honestly. Legit made it look and feel like the best version of Windows: XP, and it even runs Windows and Android apps via WINE and Waydroid.\u201d (reply to @OmarchyUpdates asking what people run Omarchy on)")]),
 dict(slug="macbook-pro-m5",name="Apple MacBook Pro (M5 / M5 Max)",distro="Omarchy (native Apple Silicon; one owner used the Aurora Omarchy installer)",overall="Works (few details)",
  wifi=U,suspend=U,camera=U,audio=U,display=U,battery=U,
  summary="Two owners posted on X in late December 2026 that they run Omarchy on M5-generation MacBook Pros. One, on an M5 Max model, says it \u201cabsolutely shreds\u201d; the other says it is stable after using the Aurora Omarchy installer. Neither gave component-level details, so Wi-Fi, sleep, camera, audio, display and battery remain unknown.",
  reports=[("@billhueyNBA on X, 2026-12-28","https://x.com/billhueyNBA/status/2137442784886002005",
   "\u201cI just got a M5 Max MacBook Pro running Omarchy and it absolutely shreds\u201d"),
   ("@Androthon on X, 2026-12-28","https://x.com/Androthon/status/2137615569989865532",
   "\u201cIt's stable. I runned the Aurora Omarchy installer on my MBP M5.\u201d")]),
 dict(slug="macbook-air-m4",name="Apple MacBook Air (M4)",distro="Omarchy (native Apple Silicon support)",overall="Works (Touch ID not working)",
  wifi=U,suspend=U,camera=U,audio="External audio works (owner report)",display="External monitor works out of the box over USB-C to HDMI, but 4K limited to 30 Hz",battery=U,
  summary="One owner on X is trying Omarchy on an M4 MacBook Air and says everything but Touch ID works well so far, so these are early impressions. They were able to connect external video and audio, and their monitor worked out of the box on a USB-C HDMI connection; the only downside they report is that 4K is only supported up to 30 Hz. Touch ID (fingerprint) does not work. Wi-Fi, sleep, webcam, speakers and battery life were not reported and are unknown.",
  reports=[("@chrsloggins on X, 2027-01-01","https://x.com/chrsloggins/status/2139074637719912768",
   "\u201cI\u2019m trying @omarchy on my M4 MacBook Air. Everything but Touch ID works well so far. I even was able to connect external video and audio. My monitor even worked out of the box on a USB-C HDMI connection. The only downside is 4k is only supported up to 30Hz. I wrote a full report if anyone on the team is interested.\u201d")]),
]
COLS=[("wifi","Wi-Fi"),("suspend","Suspend"),("camera","Camera"),("audio","Audio"),("display","Display"),("battery","Battery")]
CSS="""*{box-sizing:border-box}body{font:16px/1.5 system-ui,sans-serif;margin:0;color:#1a1a1a;background:#fafafa}
header,main,footer{max-width:960px;margin:auto;padding:1rem}header{display:flex;gap:1rem;align-items:baseline;flex-wrap:wrap}
header a{color:#333}h1 a{text-decoration:none;color:inherit}table{width:100%;border-collapse:collapse;background:#fff;font-size:.92rem}
th,td{border:1px solid #ddd;padding:.45rem;text-align:left;vertical-align:top}th{background:#f0f0f0}
.u{color:#888;font-style:italic}.ok{color:#11702f;font-weight:600}.warn{color:#9a5b00;font-weight:600}
blockquote{border-left:4px solid #ccc;margin:.5rem 0;padding:.25rem .75rem;background:#fff}
.filters{display:flex;gap:.75rem;flex-wrap:wrap;margin:.75rem 0}input,select{padding:.35rem;font:inherit}
footer{font-size:.85rem;color:#666}.buy{border:1px solid #ccc;padding:.5rem .75rem;margin:1rem 0}.buy a{display:inline-block;margin:.2rem .45rem .2rem 0;padding:.3rem .65rem;border:1px solid #888;border-radius:4px;text-decoration:none}@media(prefers-color-scheme:dark){body{background:#121212;color:#e6e6e6}table,blockquote{background:#1d1d1d}th{background:#262626}th,td{border-color:#333}header a{color:#ccc}.buy a{border-color:#666;color:#e6e6e6}}"""
def cls(v): return "u" if v==U else ("ok" if v.startswith("Works") else "warn")
def cell(v): return f'<span class="{cls(v)}">{html.escape(v)}</span>'
BASE="https://maxlothorn-7.github.io/linux-laptops/"
SITE="Linux laptops: owner reports"
def clip(t,n=155):
    t=" ".join(t.split())
    if len(t)<=n: return t
    return t[:n-1].rsplit(" ",1)[0].rstrip(",;:. ")+"\u2026"
def jsonld_html(obj):
    payload=json.dumps(obj,ensure_ascii=False,separators=(",",":")).replace("<","\\u003c")
    return f'<script type="application/ld+json">{payload}</script>'
def breadcrumbs(items):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":i+1,"name":name,"item":url} for i,(name,url) in enumerate(items)]}
def page(title,body,depth=0,desc="Owner-reported Linux and Omarchy laptop compatibility, with sources.",path="",full_title=None,jsonld=None):
    p="../"*depth
    ft=full_title or f"{title} \u00b7 {SITE}"
    et=html.escape(ft); ed=html.escape(desc,quote=True); eu=html.escape(BASE+path,quote=True)
    ld=jsonld_html(jsonld) if jsonld is not None else ""
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="google-site-verification" content="TjpcVWFtCRT0HTAodlyFz_t3EosdQ0vKlujXUvH4IUM" /><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{et}</title><meta name="description" content="{ed}"><link rel="canonical" href="{eu}"><meta property="og:type" content="website"><meta property="og:site_name" content="{SITE}"><meta property="og:title" content="{html.escape(ft,quote=True)}"><meta property="og:description" content="{ed}"><meta property="og:url" content="{eu}"><meta name="twitter:card" content="summary"><meta name="twitter:title" content="{html.escape(ft,quote=True)}"><meta name="twitter:description" content="{ed}">{ld}<link rel="stylesheet" href="{p}style.css"></head><body>
<header><h1><a href="{p}index.html">{SITE}</a></h1><nav><a href="{p}index.html">Table</a> \u00b7 <a href="{p}guides/index.html">Buyer guides</a> \u00b7 <a href="{p}about.html">About &amp; method</a> \u00b7 <a href="{p}privacy.html">Privacy</a> \u00b7 <a href="{p}submit.html">Submit a report</a></nav></header>
<main>{body}</main><footer>Every claim links to a public owner report. \u201cunknown\u201d means no report found yet, not \u201cbroken\u201d. \u00b7 <a href="{p}privacy.html">Privacy</a></footer><script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "a672c8bbb0704c30b4d89dbf8ba579fe"}}'></script></body></html>"""
from guides import GUIDES
DISCLOSURE="As an eBay Partner Network affiliate, I may earn a commission from qualifying purchases."
AMAZON_DISCLOSURE="As an Amazon Associate I earn from qualifying purchases."
AFF_HOSTS=("ebay.com","ebay.us","amazon.com")
def aff_host(u):
    if not isinstance(u,str) or not u.startswith("https://"): return ""
    parts=u.split("/")
    return parts[2].lower().split(":")[0] if len(parts)>2 else ""
def aff_ok(u, hosts=AFF_HOSTS):
    host=aff_host(u)
    return bool(host) and any(host==h or host.endswith("."+h) for h in hosts)
AFF={}
if os.path.exists("affiliate_links.json"):
    raw=json.load(open("affiliate_links.json"))
    if isinstance(raw, dict):
        for s,v in raw.items():
            if not isinstance(v, dict): continue
            u=v.get("url","")
            au=v.get("amazon_url") or ""
            if aff_ok(u) or aff_ok(au, ("amazon.com",)): AFF[s]=v
def guidelink(d):
    g=[x for x in GUIDES if any(d["slug"].startswith(r) for r in x["related"])]
    return "".join(f'<p>See also: <a href="../guides/{x["slug"]}.html">{html.escape(x["title"])}</a></p>' for x in g)
def buy_anchor(url, label):
    return f'<a href="{html.escape(url, quote=True)}" rel="sponsored nofollow noopener">{html.escape(label)}</a>'
def buybox(d):
    v=AFF.get(d["slug"])
    if not v or d["overall"].startswith("Experimental"): return ""
    links=[]
    u=v.get("url") or ""
    if aff_ok(u):
        default="Search used listings on eBay" if aff_ok(u, ("ebay.com","ebay.us")) else "Search listings on Amazon"
        links.append(buy_anchor(u, v.get("label") or default))
    au=v.get("amazon_url") or ""
    if aff_ok(au, ("amazon.com",)):
        links.append(buy_anchor(au, v.get("amazon_label") or "Search listings on Amazon"))
    if not links: return ""
    return f'<div class="buy"><p>{" ".join(links)}</p><p><small>{DISCLOSURE} {AMAZON_DISCLOSURE} We don\'t check listings; confirm the exact model and variant before buying. Affiliate links never change a compatibility status.</small></p></div>'
os.makedirs("laptops",exist_ok=True)
os.makedirs("guides",exist_ok=True)
open("style.css","w").write(CSS)
rows=""
for d in DATA:
    rows+=f'<tr data-distro="{html.escape(d["distro"].lower())}" data-text="{html.escape((d["name"]+" "+d["overall"]).lower())}"><td><a href="laptops/{d["slug"]}.html">{html.escape(d["name"])}</a></td><td>{html.escape(d["distro"])}</td><td>{cell(d["overall"])}</td>'+"".join(f"<td>{cell(d[k])}</td>" for k,_ in COLS)+f'<td>{len(d["reports"])}</td></tr>\n'
home=f"""<p>Owner reports of how specific laptops run <strong>Omarchy</strong> and other Linux setups. Each row links to its sources. Small and early: {len(DATA)} models so far, collected from owners, not tested by us. <a href="guides/index.html">Buyer guides</a>: used ThinkPads, Intel MacBooks, Surface, budget used laptops, business-laptop comparison, Apple silicon MacBooks, Windows 10 revivals, repairable and upgradeable laptops.</p>
<div class="filters"><label>Search <input id="q" placeholder="e.g. lenovo"></label>
<label>Setup <select id="d"><option value="">All</option><option value="omarchy" selected>Omarchy (any)</option></select></label>
<label>Status <select id="s"><option value="">All</option><option value="works">Works</option><option value="experimental">Experimental</option></select></label></div>
<div style="overflow-x:auto"><table id="t"><thead><tr><th>Model</th><th>Setup</th><th>Overall</th>{"".join(f"<th>{n}</th>" for _,n in COLS)}<th>Reports</th></tr></thead><tbody>
{rows}</tbody></table></div><p id="n"></p>
<script>const q=document.getElementById('q'),d=document.getElementById('d'),s=document.getElementById('s');
function f(){{let c=0;for(const r of document.querySelectorAll('#t tbody tr')){{const ok=r.dataset.text.includes(q.value.toLowerCase())&&r.dataset.distro.includes(d.value)&&r.dataset.text.includes(s.value);r.hidden=!ok;c+=ok}}document.getElementById('n').textContent=c+' model(s) shown';}}
[q,d,s].forEach(e=>e.addEventListener('input',f));f();</script>"""
home_desc=f"Owner-reported compatibility for {len(DATA)} laptops running Omarchy and other Linux setups. Wi-Fi, suspend, audio and more, each row linked to a public source."
home_ld=[
 {"@context":"https://schema.org","@type":"WebSite","name":SITE,"url":BASE,"description":home_desc},
 {"@context":"https://schema.org","@type":"ItemList","name":"Linux laptop compatibility table","numberOfItems":len(DATA),
  "itemListElement":[{"@type":"ListItem","position":i+1,"url":BASE+f"laptops/{d['slug']}.html","name":d["name"]} for i,d in enumerate(DATA)]}]
open("index.html","w").write(page("Compatibility table",home,full_title="Linux laptop compatibility table: owner reports for Omarchy and Linux",
  desc=home_desc,path="",jsonld=home_ld))
for d in DATA:
    rep="".join(f'<h3><a href="{u}">{html.escape(t)}</a></h3><blockquote>{html.escape(q)}</blockquote>' for t,u,q in d["reports"])
    tbl="".join(f"<tr><th>{n}</th><td>{cell(d[k])}</td></tr>" for k,n in COLS)
    body=f"""<h2>{html.escape(d["name"])}</h2><p><strong>Setup:</strong> {html.escape(d["distro"])} · <strong>Overall:</strong> {cell(d["overall"])}</p><p>{html.escape(d["summary"])}</p>
<table>{tbl}</table>{buybox(d)}{guidelink(d)}<h2>Owner reports</h2>{rep}<p>Own this laptop? <a href="../submit.html">Add your report</a>, especially for anything marked unknown.</p>
<h2>Other laptops on the list</h2><p>"""+" \u00b7 ".join(f'<a href="{o["slug"]}.html">{html.escape(o["name"])}</a>' for o in DATA if o["slug"]!=d["slug"])+"""</p>"""
    first=d["summary"].split(". ")[0].rstrip(".")+"."
    ds="Omarchy" if d["distro"].startswith("Omarchy") else d["distro"].split(" (")[0]
    ldesc=clip(f'{d["name"]} on {ds}: {d["overall"]}. {first}')
    lpath=f"laptops/{d['slug']}.html"
    lurl=BASE+lpath
    laptop_ld=[
     {"@context":"https://schema.org","@type":"TechArticle","headline":f'{d["name"]} on {ds}: owner reports',
      "description":ldesc,"url":lurl,"mainEntityOfPage":lurl,"dateModified":"2026-12-27",
      "author":{"@type":"Organization","name":SITE},"publisher":{"@type":"Organization","name":SITE},
      "about":{"@type":"Product","name":d["name"]}},
     breadcrumbs([("Home",BASE),(d["name"],lurl)])]
    open(lpath,"w").write(page(d["name"],body,1,desc=ldesc,path=lpath,
      full_title=f'{d["name"]} on {ds}: owner reports',jsonld=laptop_ld))
about="""<h2>About &amp; methodology</h2><p>This site collects <em>public, first-hand owner reports</em> of how laptops run Omarchy and other Linux setups.</p>
<ul><li>Every compatibility claim links to its source. We don't test hardware ourselves (yet).</li><li>“Unknown” means nobody has reported on it yet. It doesn't mean the feature is broken.</li>
<li>Overall status follows the report: <em>Works</em>, <em>Works (minor fix)</em>, <em>Experimental</em>, or <em>Problems</em>.</li><li>Quotes are copied word for word. Reports are dated, and newer kernels and Omarchy releases can change results.</li>
<li>Corrections are welcome via the <a href="submit.html">submit page</a>.</li></ul>
<h2>Affiliate disclosure</h2><p>"""+DISCLOSURE+""" """+AMAZON_DISCLOSURE+""" Some laptop pages and buyer guides may include eBay and Amazon links marked with this notice. Owner reports stay free to read, and affiliate links never change a compatibility status.</p>
<p>Not affiliated with Omarchy, Basecamp, or any laptop manufacturer. See the <a href="privacy.html">privacy policy</a>.</p>"""
open("about.html","w").write(page("About",about,full_title="About and method: how this Linux laptop list is sourced",desc="How the list works: public first-hand owner reports only, every claim linked to its source, and unknown means nobody has reported yet.",path="about.html"))
privacy="""<h2>Privacy policy</h2>
<p>This site is a static directory of public owner reports. We do not sell personal data.</p>
<ul>
<li><strong>Affiliate links.</strong> Some pages include eBay Partner Network and Amazon Associates search links. If you follow one of those links, eBay or Amazon may set their own cookies and collect data under their privacy policies. We do not receive your name, email, or payment details from those sites.</li>
<li><strong>Analytics.</strong> We use Cloudflare Web Analytics, a privacy-friendly service that reports aggregate page views. It does not use cookies to track you across sites, and we do not use it to identify individual visitors.</li>
<li><strong>No accounts.</strong> There is no login, newsletter, or comment form on this site. Submitting a report happens on GitHub, which has its own privacy policy.</li>
<li><strong>Contact.</strong> Questions about a listing or a report can be opened as a <a href="https://github.com/MaxLoThorn-7/linux-laptops/issues/new">GitHub issue</a>.</li>
</ul>
<p>See also <a href="about.html">About &amp; method</a> for the affiliate disclosure.</p>"""
open("privacy.html","w").write(page("Privacy",privacy,full_title="Privacy policy: affiliate links and analytics",desc="How this site handles affiliate links to eBay and Amazon, and privacy-friendly Cloudflare Web Analytics. No cookies for tracking and no personal data sold.",path="privacy.html"))
submit="""<h2>Submit your report</h2><p>Own a laptop running Omarchy or another Linux setup? Send us:</p><ol>
<li>Exact model (and CPU/GPU variant)</li><li>Distro and version (e.g. Omarchy 3.6), kernel if known</li>
<li>For each item, say works / needed a fix / broken / not tested: Wi-Fi, Bluetooth, suspend/resume, camera, audio, internal display, external displays, battery life, fingerprint</li>
<li>Any fixes you applied</li><li>Optionally, a public link (X post, Reddit, blog) we can cite</li></ol>
<p><strong>GitHub issues:</strong> <a href="https://github.com/MaxLoThorn-7/linux-laptops/issues/new">Open a new issue on GitHub</a></p>
<p>We only publish what you report. Anything you don't mention stays “unknown”.</p>"""
open("submit.html","w").write(page("Submit a report",submit,full_title="Submit a Linux laptop report: what to include",desc="Own a laptop running Omarchy or another Linux setup? Here is what to send us: exact model, distro, and what works or needed a fix.",path="submit.html"))
gi="<h2>Buyer guides</h2><p>Each guide collects the owner reports for one family of laptops, with sources. We haven't tested these machines.</p><ul>"+"".join(f'<li><a href="{g["slug"]}.html">{html.escape(g["title"])}</a>: {html.escape(g["desc"])}</li>' for g in GUIDES)+"</ul>"
gi_desc="Buyer guides built from public owner reports of Omarchy on used ThinkPads, Intel MacBooks, Microsoft Surface devices, budget used laptops, business laptops, Apple silicon MacBooks, Windows 10 machines, and repairable or upgradeable laptops."
gi_url=BASE+"guides/index.html"
gi_ld=[
 {"@context":"https://schema.org","@type":"Article","headline":"Buyer guides: used laptops for Omarchy, from owner reports",
  "description":gi_desc,"url":gi_url,"mainEntityOfPage":gi_url,"dateModified":"2026-12-27",
  "author":{"@type":"Organization","name":SITE},"publisher":{"@type":"Organization","name":SITE}},
 breadcrumbs([("Home",BASE),("Buyer guides",gi_url)])]
open("guides/index.html","w").write(page("Buyer guides",gi,1,desc=gi_desc,path="guides/index.html",full_title="Buyer guides: used laptops for Omarchy, from owner reports",jsonld=gi_ld))
for g in GUIDES:
    gpath=f"guides/{g['slug']}.html"
    gurl=BASE+gpath
    g_ld=[
     {"@context":"https://schema.org","@type":"Article","headline":g["title"],"description":g["desc"],
      "url":gurl,"mainEntityOfPage":gurl,"dateModified":"2026-12-27",
      "author":{"@type":"Organization","name":SITE},"publisher":{"@type":"Organization","name":SITE}},
     breadcrumbs([("Home",BASE),("Buyer guides",gi_url),(g["title"],gurl)])]
    open(gpath,"w").write(page(g["title"],g["body"],1,desc=g["desc"],path=gpath,full_title=g["title"],jsonld=g_ld))
print("built",len(DATA),"guides",len(GUIDES),"aff",len(AFF))

# sitemap, robots
BASE="https://maxlothorn-7.github.io/linux-laptops/"
urls=["", "about.html", "privacy.html", "submit.html", "guides/index.html"]+[f"guides/{g['slug']}.html" for g in GUIDES]+[f"laptops/{d['slug']}.html" for d in DATA]
open("sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{BASE}{u}</loc></url>\n" for u in urls)+"</urlset>\n")
open("robots.txt","w").write("User-agent: *\nAllow: /\nSitemap: https://maxlothorn-7.github.io/linux-laptops/sitemap.xml\n")
