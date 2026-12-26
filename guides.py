# Buyer guides built from the owner reports in build.py DATA. Prose only restates sourced reports.
import html, json, os
NOTE=('<p><em>These guides collect public owner reports. We haven\'t tested these machines ourselves. '
 '"Unknown" means nobody has reported on that part yet, not that it fails. A "works" report means one owner said it worked for them, '
 'not that every feature is confirmed. Reports are dated; newer releases can change results. Last reviewed: Dec 26, 2026.</em></p>')
def X(u,t="source"): return f'<a href="{u}">{t}</a>'
def L(slug,t): return f'<a href="../laptops/{slug}.html">{t}</a>'
def G(slug,t): return f'<a href="{slug}.html">{t}</a>'
_AFF_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "affiliate_links.json")
_AFF = json.load(open(_AFF_PATH)) if os.path.exists(_AFF_PATH) else {}
DISCLOSURE = "As an eBay Partner Network affiliate, I may earn a commission from qualifying purchases."
AMAZON_DISCLOSURE = "As an Amazon Associate I earn from qualifying purchases."
def _aff_host(u):
    if not isinstance(u, str) or not u.startswith("https://"): return ""
    parts = u.split("/")
    return parts[2].lower().split(":")[0] if len(parts) > 2 else ""
def _aff_ok(u, hosts):
    host = _aff_host(u)
    return bool(host) and any(host == h or host.endswith("." + h) for h in hosts)
def _buy_anchor(url, label):
    return f'<a href="{html.escape(url, quote=True)}" rel="sponsored nofollow noopener">{html.escape(label)}</a>'
def buys(slugs, note):
    missing = [s for s in slugs if s not in _AFF]
    if missing:
        raise SystemExit("affiliate slug missing from affiliate_links.json: " + ", ".join(missing))
    items = []
    for s in slugs:
        v = _AFF[s] if isinstance(_AFF.get(s), dict) else {}
        links = []
        url = v.get("url") or ""
        if _aff_ok(url, ("ebay.com", "ebay.us", "amazon.com")):
            default = "Search used listings on eBay" if _aff_ok(url, ("ebay.com", "ebay.us")) else "Search listings on Amazon"
            links.append(_buy_anchor(url, v.get("label") or default))
        au = v.get("amazon_url") or ""
        if _aff_ok(au, ("amazon.com",)):
            links.append(_buy_anchor(au, v.get("amazon_label") or "Search listings on Amazon"))
        if links:
            items.append("<li>" + " · ".join(links) + "</li>")
    return ('<h3>Search used listings</h3><div class="buy"><p>' + html.escape(note) + '</p><ul>'
            + "".join(items) + '</ul><p><small>' + DISCLOSURE + " " + AMAZON_DISCLOSURE
            + " We don't check listings; confirm the exact model and variant before buying. Affiliate links never change a compatibility status.</small></p></div>")
GUIDES=[
dict(slug="used-thinkpads",title="Used ThinkPads on Omarchy: what owners report",
 desc="Owner reports of Omarchy on seven ThinkPad models (T480, T490s, T14s Gen 3, T14 Gen 2, T470s, T450, X200), with sources and what is still unreported.",
 related=["lenovo-thinkpad-"],
 body=f"""<h2>Used ThinkPads on Omarchy: what owners report</h2>{NOTE}
<p>We have owner reports for seven ThinkPad models. All but the T480 rest on a single owner. None of these reports itemizes Wi-Fi or suspend.</p>
<table><tr><th>Model</th><th>Reports</th><th>What owners said</th><th>Still unreported</th></tr>
<tr><td>{L("lenovo-thinkpad-t480","T480 (2018)")}</td><td>3</td><td>One owner: "Tell me a better laptop than a T480 running Omarchy" ({X("https://x.com/Compilethings/status/2116222826080276868")}). Another runs one as a home server ({X("https://x.com/karthikraju391/status/2110597761125261629")}). A third says its two batteries showed as one until they had the battery panel rewritten ({X("https://x.com/Ruth_Kant_/status/2116582360812867659")}).</td><td>Wi-Fi, suspend, camera, audio, display</td></tr>
<tr><td>{L("lenovo-thinkpad-t490s","T490s")}</td><td>1</td><td>i7-8665U, 32 GB; bought used for $150 (owner's price, Oct 2026). "Omarchy runs great"; says the feel is worse than a MacBook and it isn't modular ({X("https://x.com/doomcheeks666/status/2114819445843771736")}).</td><td>All itemized components</td></tr>
<tr><td>{L("lenovo-thinkpad-t14s-gen-3","T14s Gen 3")}</td><td>1</td><td>"Absolutely flies." Intel or AMD version not stated ({X("https://x.com/fcuk112/status/2112690323398791443")}).</td><td>All itemized components</td></tr>
<tr><td>{L("lenovo-thinkpad-t14-gen-2-intel","T14 Gen 2 (Intel)")}</td><td>1</td><td>"A dream laptop"; screen hard to see in bright light, a panel limitation ({X("https://x.com/maietta/status/2114089169165455740")}).</td><td>All itemized components</td></tr>
<tr><td>{L("lenovo-thinkpad-t470s","T470s")}</td><td>1</td><td>Daily travel/dev laptop (16 GB, 1 TB); no hardware details ({X("https://x.com/Survis_com/status/2115987058741166535")}).</td><td>All itemized components</td></tr>
<tr><td>{L("lenovo-thinkpad-t450","T450")}</td><td>1</td><td>"Everything works out of the box" ({X("https://www.reddit.com/r/omarchy/comments/1o66zj1/hardware_suggestions_for_omarchy/")}).</td><td>Nothing itemized</td></tr>
<tr><td>{L("lenovo-thinkpad-x200","X200 (2008)")}</td><td>1</td><td>A pre-release Omarchy build installed in 2m 32s. That is an install report, not a daily-use report ({X("https://x.com/jonnyheggheim/status/2115482194097414165")}).</td><td>All itemized components</td></tr></table>
<h3>Reading these reports</h3><ul>
<li>A report covers the exact model the owner named. A T480 and a T480s are different laptops, and the T14 and T14s generations come in Intel and AMD versions. We don't carry a report over to a model or version nobody has reported on.</li>
<li>The T480 has the most reports here (three) and one documented quirk with dual batteries. Its Wi-Fi and suspend are still unreported.</li>
<li>The X200 report is from a pre-release build on an 18-year-old machine, so we mark it experimental.</li>
<li>For a side-by-side of ThinkPads with Latitudes and EliteBooks, see {G("thinkpad-vs-latitude-vs-elitebook","ThinkPad vs Dell Latitude vs HP EliteBook for Omarchy")}.</li></ul>
<h3>General used-laptop checks (general advice, not from these reports)</h3><ul>
<li>Ask the seller for the battery's health or wear figure. Battery wear differs from unit to unit; the T490s owner reported 90% on theirs.</li>
<li>Ask whether a BIOS/supervisor password is set. Former business laptops sometimes arrive locked.</li>
<li>Check that the listing names the exact model and CPU.</li></ul>
{buys(["lenovo-thinkpad-t480","lenovo-thinkpad-t490s","lenovo-thinkpad-t14s-gen-3","lenovo-thinkpad-t14-gen-2-intel","lenovo-thinkpad-t470s","lenovo-thinkpad-t450"],"These links cover the ThinkPads in this guide that have everyday owner reports. The X200 is left out: its only report is a pre-release install, and that page is marked experimental.")}"""),
dict(slug="intel-macbooks",title="Old Intel MacBooks on Omarchy: what owners report",
 desc="Owner reports of Omarchy on the 2015 Intel MacBook Pro, the 2016 15-inch Touch Bar MacBook Pro, the 2019 Intel T2 MacBook Pro, and the 2020 13-inch Intel MacBook Pro (MacBookPro16,2), with sources.",
 related=["macbook-pro-2015","macbook-pro-2016-touch-bar","macbook-pro-2019-intel","macbook-pro-13-2020-intel"],
 body=f"""<h2>Old Intel MacBooks on Omarchy: what owners report</h2>{NOTE}
<p>Our owner reports cover four Intel MacBook Pro models so far.</p>
<table><tr><th>Model</th><th>Reports</th><th>What owners said</th><th>Reported issues</th></tr>
<tr><td>{L("macbook-pro-2015","MacBook Pro (2015, Intel)")}</td><td>2</td><td>A 13" owner: "works like I bought the laptop yesterday" ({X("https://x.com/vladmariang/status/2108285563728240957")}). A second owner (screen size not stated): "works great" ({X("https://x.com/teddybear_lost/status/2107891169464074290")}).</td><td>None reported; no component itemized</td></tr>
<tr><td>{L("macbook-pro-2016-touch-bar","MacBook Pro 15\" Touch Bar (2016, Intel)")}</td><td>2</td><td>Up and running in about five minutes; owner praises the panel and says it runs a little warm when pushed at 4K ({X("https://x.com/ggcripto/status/2115907647245578318")}). A second owner says Omarchy made their 2016 MacBook Pro work again, screen size not stated ({X("https://x.com/bjorndunkel/status/2115919534255440038")}).</td><td>Sound needed a fix: a missing T1 chip firmware piece plus enabling the speaker channel ({X("https://x.com/ggcripto/status/2115939700082868337")})</td></tr>
<tr><td>{L("macbook-pro-2019-intel","MacBook Pro (2019, Intel T2)")}</td><td>8</td><td>A 16" owner: "Extremely smooth and it runs faster than ever" ({X("https://x.com/ranniger/status/2136476011923742753")}). A 13" 2018/2019 owner says Touch ID isn't supported yet ({X("https://x.com/sergiopjr22/status/2136449785788014663")}).</td><td>Several owners had to install or enable the Apple Wi-Fi driver manually. One owner reports 2–3h battery life even with a new battery; another hit an 80% charge-limit bug after a kernel upgrade. One owner on 4.6.0rc1-2 reports t2fanrd loses manual fan control after sleep until the service is restarted. Camera, audio and display unreported.</td></tr>
<tr><td>{L("macbook-pro-13-2020-intel","MacBook Pro 13\" (2020, Intel, MacBookPro16,2)")}</td><td>1</td><td>Installed on his son's laptop ({X("https://x.com/jpgehrig/status/2129282730508837293")}).</td><td>Wi-Fi needed the T2 driver installed from the terminal. Suspend, camera, audio, display and battery unreported.</td></tr></table>
<h3>Reading these reports</h3><ul>
<li>The 2016 Touch Bar owner warns they skipped keeping Apple's EFI partition; read the install notes before wiping the drive.</li>
<li>The 2019 reports cover Intel T2 MacBook Pros, including a 16-inch model and a 13-inch 2018/2019 machine. The 2020 report is only the model the owner named, MacBookPro16,2 (13-inch, four Thunderbolt ports, T2 chip). We have no reports for 2017, or for other 2020 Intel MacBook Pro variants.</li>
<li>Apple silicon Macs are separate and use Omarchy's newer native support: see {G("apple-silicon-macbooks","Apple Silicon MacBooks on Omarchy")}, plus the {L("macbook-air-m1-2020","M1 MacBook Air")} and {L("macbook-pro-m1-2020","M1 MacBook Pro")} pages.</li></ul>
<h3>Checks before buying a used Intel Mac (Apple's documentation)</h3><ul>
<li>Ask whether a firmware password is set. On an Intel Mac it blocks starting up from any disk other than the chosen startup disk, and Apple removes a forgotten one only with proof of purchase (<a href="https://support.apple.com/en-us/102384">Apple: Set a firmware password on your Mac</a>).</li>
<li>Ask the seller to follow Apple's steps for preparing a Mac for sale, including signing out and erasing it (<a href="https://support.apple.com/en-us/102773">Apple: What to do before you sell your Mac</a>). Apple's Activation Lock applies to Macs with Apple silicon or the T2 chip (<a href="https://support.apple.com/en-us/102541">Apple: Activation Lock for Mac</a>).</li>
<li>Confirm the exact year and screen size from the model, not the listing title. One owner here wrote "I think it's from 2016."</li></ul>
{buys(["macbook-pro-2015","macbook-pro-2016-touch-bar","macbook-pro-2019-intel","macbook-pro-13-2020-intel"],"These links cover the four Intel MacBook Pros this guide reports on. Apple silicon Macs are separate pages and are not linked here.")}"""),
dict(slug="surface",title="Microsoft Surface on Omarchy: what owners report",
 desc="Owner reports of Omarchy on Surface Laptop 3, Surface Pro 3, Surface Go, Surface Laptop 1st Gen and the experimental Surface Laptop 7 Snapdragon, with sources.",
 related=["surface-"],
 body=f"""<h2>Microsoft Surface on Omarchy: what owners report</h2>{NOTE}
<p>Most Surface entries rest on one owner. Nobody in these reports has described the Type Cover keyboard or the pen.</p>
<table><tr><th>Device</th><th>Reports</th><th>What owners said</th><th>Notes</th></tr>
<tr><td>{L("surface-laptop-3","Surface Laptop 3 (2019)")}</td><td>3</td><td>One owner: "running perfectly fine" ({X("https://x.com/ymanyen3/status/2090070452203061343")}). In {X("https://www.reddit.com/r/omarchy/comments/1wpaf6b/omarchy_on_surface_laptop/","this Reddit thread")}, one owner needed the linux-surface kernel plus tweaks so audio starts with the system; another says theirs (8 GB) runs great without that kernel, camera untested.</td><td>Owners differ on audio and the kernel</td></tr>
<tr><td>{L("surface-pro-3","Surface Pro 3 (2014)")}</td><td>1</td><td>Straightforward install; touchscreen works with no setup; GPS works ({X("https://x.com/KuritoL/status/2116520088970944891")}, {X("https://x.com/KuritoL/status/2116523341423206894","follow-up")}).</td><td>Battery, Type Cover, pen unreported</td></tr>
<tr><td>{L("surface-go-2018","Surface Go (2018)")}</td><td>1</td><td>Installed in five minutes, "everything just worked" ({X("https://x.com/mrelph/status/2117394175125750119")}).</td><td>Variant and components not stated</td></tr>
<tr><td>{L("surface-laptop-1st-gen","Surface Laptop (1st Gen)")}</td><td>1</td><td>Now runs Omarchy because it can't run Windows 11 ({X("https://x.com/ThrowATwit/status/2115160421242196136")}).</td><td>No details</td></tr>
<tr><td>{L("surface-laptop-7-snapdragon","Surface Laptop 7 13.8\" (Snapdragon X Plus)")}</td><td>1</td><td>A developer's in-progress ARM build; only IR face unlock is reported working ({X("https://x.com/qBitnaut/status/2108350982627233807")}).</td><td>Experimental; everything else unreported</td></tr></table>
<h3>Reading these reports</h3><ul>
<li>If you need the Type Cover or pen, no report here covers them.</li>
<li>The Surface Laptop 7 entry describes an in-development build, not a ready install.</li>
<li>Reports don't carry over to other Surface models or CPU variants.</li></ul>
<h3>General used-device checks (general advice, not from these reports)</h3><ul>
<li>Confirm the exact model and CPU/memory variant.</li><li>Ask about battery condition and whether a working charger is included.</li>
<li>If you need a keyboard, confirm the Type Cover is included.</li></ul>
{buys(["surface-laptop-3","surface-pro-3","surface-go-2018","surface-laptop-1st-gen"],"These links cover the Surface devices in this guide with everyday owner reports. The Surface Laptop 7 Snapdragon is left out: that entry is an in-progress build marked experimental.")}"""),
dict(slug="best-under-300",title="Best used laptops for Omarchy under $300",
 desc="Used ThinkPads, Latitudes, EliteBooks and older Intel Macs that owners already run on Omarchy, with the prices they reported and the caveats still on those pages.",
 related=["lenovo-thinkpad-t450","lenovo-thinkpad-t14s-gen-3","lenovo-thinkpad-t14-gen-2-intel","lenovo-thinkpad-t490s","lenovo-thinkpad-t470s","lenovo-thinkpad-t480","lenovo-thinkpad-x1-carbon","lenovo-thinkpad-e14","lenovo-thinkpad-x13","lenovo-thinkpad-t420","lenovo-thinkpad-p14s","dell-latitude-","hp-elitebook-","macbook-pro-2015","macbook-pro-2016-touch-bar","macbook-pro-2019-intel","macbook-pro-13-2020-intel"],
 body=f"""<h2>Best used laptops for Omarchy under $300</h2>{NOTE}
<p>This guide highlights used models already on the list that owners describe as old, refurbished, cheap, or bought for a stated price. We do not track live market prices. Only a few owners named what they paid. Check the current listing against a $300 budget before you buy. Experimental pages are left out of the buy links.</p>
<h3>Prices owners actually reported</h3>
<table><tr><th>Model</th><th>Owner-reported price</th><th>What the owner said</th></tr>
<tr><td>{L("lenovo-thinkpad-t490s","ThinkPad T490s")}</td><td>$150 used (Oct 2026)</td><td>i7-8665U, 32 GB RAM, 512 GB NVMe; "Omarchy runs great"; feel worse than a MacBook; not modular ({X("https://x.com/doomcheeks666/status/2114819445843771736")}).</td></tr>
<tr><td>{L("lenovo-thinkpad-x13","ThinkPad X13 Gen 1")}</td><td>about $250 refurbished</td><td>Gen 1 Intel i5, 16 GB; good battery life, quiet fans, great keyboard; Files app opened partly off-screen ({X("https://x.com/Flickory/status/2109016145663504829")}). Other owners say refurbished first-generation units go for a few hundred dollars.</td></tr>
<tr><td>{L("lenovo-thinkpad-t14s-gen-3","ThinkPad T14s Gen 3")}</td><td>a couple of hundred pounds</td><td>"Absolutely flies." Intel or AMD version not stated ({X("https://x.com/fcuk112/status/2112690323398791443")}).</td></tr>
<tr><td>{L("lenovo-thinkpad-x1-carbon","ThinkPad X1 Carbon Gen 10")}</td><td>about $300, 32 GB RAM</td><td>Owner mains this machine. That figure sits at the top of a $300 budget ({X("https://x.com/backmeupplz/status/2120923887227789327")}).</td></tr></table>
<p>No Latitude, EliteBook, or Intel Mac owner on this list named a purchase price. Those pages still describe used or older machines; confirm the asking price yourself.</p>
<h3>ThinkPads owners already run</h3>
<table><tr><th>Model</th><th>Overall</th><th>Pros from owner reports</th><th>Caveats from owner reports</th></tr>
<tr><td>{L("lenovo-thinkpad-t480","T480 (2018)")}</td><td>Works (minor fix)</td><td>Three owners. One asks who has a better Omarchy laptop. Another uses it as a home server.</td><td>Dual batteries showed as one until the battery panel was rewritten. Wi-Fi, suspend, camera, audio and display unreported.</td></tr>
<tr><td>{L("lenovo-thinkpad-t490s","T490s")}</td><td>Works</td><td>Bought used for $150; Omarchy runs great; slim.</td><td>Owner says the feel is worse than a MacBook and it is not modular. Components not itemized.</td></tr>
<tr><td>{L("lenovo-thinkpad-t14s-gen-3","T14s Gen 3")}</td><td>Works</td><td>"Absolutely flies"; owner says used units can be had for a couple of hundred pounds.</td><td>Intel or AMD not stated. Components not itemized.</td></tr>
<tr><td>{L("lenovo-thinkpad-t14-gen-2-intel","T14 Gen 2 (Intel)")}</td><td>Works</td><td>"A dream laptop"; "great little workhorses."</td><td>Screen hard to see in bright outdoor light, a panel limitation. Components not itemized.</td></tr>
<tr><td>{L("lenovo-thinkpad-t470s","T470s")}</td><td>Works (few details)</td><td>16 GB RAM, 1 TB storage; now a travel laptop for building applications.</td><td>No hardware details reported.</td></tr>
<tr><td>{L("lenovo-thinkpad-t450","T450")}</td><td>Works</td><td>"Everything works out of the box."</td><td>Single tester; nothing itemized.</td></tr>
<tr><td>{L("lenovo-thinkpad-t420","T420")}</td><td>Works</td><td>Owner is learning Omarchy on it; even the fingerprint reader works.</td><td>Wi-Fi, suspend, camera, audio, display and battery unreported.</td></tr>
<tr><td>{L("lenovo-thinkpad-x13","X13")}</td><td>Works</td><td>Several Gen 1 owners. Fast installs. One Gen 1 Intel owner praises battery life, quiet fans and keyboard. DHH bought an X13 with Omarchy preinstalled and says it "runs great" (generation not stated).</td><td>One Gen 1 AMD owner on Omarchy 3 said forced high-performance mode overheated the machine until noticed. Wi-Fi, suspend, webcam, audio and external displays unreported.</td></tr>
<tr><td>{L("lenovo-thinkpad-x1-carbon","X1 Carbon")}</td><td>Works (fingerprint varies)</td><td>Seven owners, Gen 3 through Gen 13 Aura, all happy. Older machines "never felt so fast."</td><td>Fingerprint failed for a Gen 3 owner; a 2021 model needed <code>omarchy update</code> after a fingerprint setup error. Generations differ. Components otherwise unreported.</td></tr>
<tr><td>{L("lenovo-thinkpad-e14","E14")}</td><td>Works (fingerprint varies by sensor)</td><td>Gen 6 owners: "works great" / "works very good." Gen 3 install took 31 seconds.</td><td>Fingerprint support varies by sensor. An open report says the ELAN reader in some Gen 3/4 machines enrolls and then never matches with the stock driver.</td></tr>
<tr><td>{L("lenovo-thinkpad-p14s","P14s")}</td><td>Works (wake quirk)</td><td>Several owners. One uses a Gen 2 full time with external displays. One owner says battery and performance are excellent (generation not stated).</td><td>Gen 2 owner listed unpredictable wake-up. Wi-Fi, camera and audio unreported. AMD vs Intel often not stated.</td></tr></table>
<p>The {L("lenovo-thinkpad-x200","ThinkPad X200")} is on the list, but its only report is a pre-release install on 2008 hardware, so that page is marked experimental and is not linked for buying here. See also {G("used-thinkpads","Used ThinkPads on Omarchy")}.</p>
<h3>Dell Latitudes owners already run</h3>
<table><tr><th>Model</th><th>Overall</th><th>Pros from owner reports</th><th>Caveats from owner reports</th></tr>
<tr><td>{L("dell-latitude-7440","Latitude 7440 (2023)")}</td><td>Works (Bluetooth quirk)</td><td>Install was "really smooth"; later called "smooth as butter" on the Latitude set up for the owner's dad.</td><td>On Omarchy 4.0.0-1 with Intel AX211, turning Bluetooth off from the panel removed the radio until suspend/resume or reboot. Suspend, camera, audio, display and battery unreported. No owner named a price.</td></tr>
<tr><td>{L("dell-latitude-5285","Latitude 5285 (2017)")}</td><td>Works (few details)</td><td>Old i5-7300U / 8 GB machine; install took about 8 minutes; "runs pretty snappy."</td><td>No specific hardware reported, including the touchscreen and pen.</td></tr>
<tr><td>{L("dell-latitude-7350-detachable","Latitude 7350 Detachable")}</td><td>Works (needs fixes)</td><td>Owner published the fixes he needed.</td><td>Sound needed several fixes; cameras not exposed through PipeWire; Chromium display artifacts unresolved. More of a tinkerer's machine. Wi-Fi and battery unreported.</td></tr></table>
<h3>HP EliteBooks owners already run</h3>
<table><tr><th>Model</th><th>Overall</th><th>Pros from owner reports</th><th>Caveats from owner reports</th></tr>
<tr><td>{L("hp-elitebook-840","EliteBook 840")}</td><td>Works (fingerprint varies by generation)</td><td>Described on the model page as a common cheap used laptop. G3 installed in 5m 27s. G4 owner: feels 3 to 4 times faster than Windows 11, no fan noise. G7 owner: very fast, USB-C charging, fingerprint worked automatically. G8 owner reused RAM and SSD from an old Dell.</td><td>Fingerprint support differs by generation; an open issue says the G6 Synaptics/Validity reader has no stock libfprint driver. G4 owner built a third-party fan-control add-on. Wi-Fi, suspend, webcam, audio, display and battery unreported.</td></tr>
<tr><td>{L("hp-elitebook-830","EliteBook 830")}</td><td>Works (fingerprint fix on G8)</td><td>Described as a common refurbished business laptop. G6 owner: battery died in about an hour on Windows, then "goes for hours" on Omarchy and apps perform like new.</td><td>G8 fingerprint needed about an hour of AI-assisted work. x360 830 G10 owner: external monitor loses signal after idle or USB-C replug. Wi-Fi, suspend, webcam, audio and built-in display unreported.</td></tr>
<tr><td>{L("hp-elitebook-860-850","EliteBook 860 G9 and 850")}</td><td>Works</td><td>Used 860 G9: Wi-Fi and other drivers worked out of the box; Omarchy 4 install under two minutes; fingerprint now works out of the box. 850 owner prefers the wider screen for tiling.</td><td>860 G9 owner spent longer in the BIOS turning off Secure Boot than installing. One USB-C dual-monitor glitch after scaling changes, later fixed. Suspend, webcam, audio and battery unreported. 850 generation not stated.</td></tr></table>
<h3>Older Intel Macs owners already run</h3>
<table><tr><th>Model</th><th>Overall</th><th>Pros from owner reports</th><th>Caveats from owner reports</th></tr>
<tr><td>{L("macbook-pro-2015","MacBook Pro (2015, Intel)")}</td><td>Works</td><td>Two owners: "works like I bought the laptop yesterday" and "works great."</td><td>Neither itemized components. Screen size stated only by one owner (13-inch).</td></tr>
<tr><td>{L("macbook-pro-2016-touch-bar","MacBook Pro 15\" Touch Bar (2016)")}</td><td>Works (minor fix)</td><td>Up and running in about five minutes; owner praises the panel.</td><td>Sound needed a T1 firmware piece and the speaker channel enabled. Owner warns they skipped keeping Apple's EFI partition. Runs a little warm at 4K.</td></tr>
<tr><td>{L("macbook-pro-2019-intel","MacBook Pro (2019, Intel T2)")}</td><td>Works (minor fixes)</td><td>Eight owners. A 16-inch owner: "Extremely smooth and it runs faster than ever."</td><td>Several owners had to install or enable the Apple Wi-Fi driver manually. One owner reports 2–3 hours of real-world battery even with a new battery. Touch ID not supported yet on the 13-inch 2018/2019 model. One owner reports t2fanrd loses manual fan control after sleep.</td></tr>
<tr><td>{L("macbook-pro-13-2020-intel","MacBook Pro 13\" (2020, Intel)")}</td><td>Works (minor fix)</td><td>Installed on the owner's son's MacBookPro16,2.</td><td>T2 Wi-Fi driver had to be installed from the terminal. Other components unreported.</td></tr></table>
<p>See also {G("intel-macbooks","Old Intel MacBooks on Omarchy")}. Apple silicon Macs are a separate guide: {G("apple-silicon-macbooks","Apple Silicon MacBooks on Omarchy")}.</p>
<h3>Reading these reports</h3><ul>
<li>A $300 budget is a shopping constraint, not a compatibility rating. Confirm the current price, the exact model, RAM, storage and battery wear on the listing.</li>
<li>Most of these pages still mark Wi-Fi, suspend, camera, audio, display or battery as unknown. Unknown means nobody has reported it yet.</li>
<li>Business laptops sometimes arrive with a BIOS password. Ask the seller.</li></ul>
{buys(["lenovo-thinkpad-t480","lenovo-thinkpad-t490s","lenovo-thinkpad-t14s-gen-3","lenovo-thinkpad-t14-gen-2-intel","lenovo-thinkpad-t470s","lenovo-thinkpad-t450","lenovo-thinkpad-t420","lenovo-thinkpad-x13","lenovo-thinkpad-x1-carbon","lenovo-thinkpad-e14","lenovo-thinkpad-p14s","dell-latitude-7440","dell-latitude-5285","dell-latitude-7350-detachable","hp-elitebook-840","hp-elitebook-830","hp-elitebook-860-850","macbook-pro-2015","macbook-pro-2016-touch-bar","macbook-pro-2019-intel","macbook-pro-13-2020-intel"],"These links cover the used ThinkPads, Latitudes, EliteBooks and Intel MacBook Pros discussed above. The experimental ThinkPad X200 is left out.")}"""),
dict(slug="thinkpad-vs-latitude-vs-elitebook",title="ThinkPad vs Dell Latitude vs HP EliteBook for Omarchy",
 desc="Owner reports comparing ThinkPad, Dell Latitude and HP EliteBook models already on the list, with sources, caveats and buy links.",
 related=["lenovo-thinkpad-","dell-latitude-","hp-elitebook-"],
 body=f"""<h2>ThinkPad vs Dell Latitude vs HP EliteBook for Omarchy</h2>{NOTE}
<p>These three business lines are the used machines owners mention most often. This comparison uses only the reports already on the model pages. We have far more ThinkPad pages than Latitude or EliteBook pages, so the ThinkPad column is wider, not automatically better.</p>
<table><tr><th></th><th>ThinkPad</th><th>Dell Latitude</th><th>HP EliteBook</th></tr>
<tr><td>Models on the list</td><td>{L("lenovo-thinkpad-t480","T480")}, {L("lenovo-thinkpad-t490s","T490s")}, {L("lenovo-thinkpad-t14s-gen-3","T14s Gen 3")}, {L("lenovo-thinkpad-t14-gen-2-intel","T14 Gen 2 Intel")}, {L("lenovo-thinkpad-t470s","T470s")}, {L("lenovo-thinkpad-t450","T450")}, {L("lenovo-thinkpad-t420","T420")}, {L("lenovo-thinkpad-x13","X13")}, {L("lenovo-thinkpad-x1-carbon","X1 Carbon")}, {L("lenovo-thinkpad-e14","E14")}, {L("lenovo-thinkpad-p14s","P14s")}, {L("lenovo-thinkpad-p1-gen-7","P1 Gen 7")}, {L("lenovo-thinkpad-x200","X200")} (experimental)</td><td>{L("dell-latitude-7440","Latitude 7440")}, {L("dell-latitude-5285","Latitude 5285")}, {L("dell-latitude-7350-detachable","Latitude 7350 Detachable")}</td><td>{L("hp-elitebook-840","EliteBook 840")}, {L("hp-elitebook-830","EliteBook 830")}, {L("hp-elitebook-860-850","EliteBook 860 G9 and 850")}</td></tr>
<tr><td>What owners repeat</td><td>Several older and mid-range ThinkPads "just work" or "fly." X13 and X1 Carbon have the most owners.</td><td>7440 install was smooth. 5285 "runs pretty snappy." 7350 Detachable needed published fixes.</td><td>840 and 830 owners describe fast installs on used or refurbished units. 860 G9 Wi-Fi worked out of the box.</td></tr>
<tr><td>Recurring caveats</td><td>Fingerprint varies on X1 Carbon and E14. T480 dual-battery panel. P14s Gen 2 unpredictable wake-up. Most pages still leave Wi-Fi and suspend unknown.</td><td>7440 Bluetooth radio disappeared after a panel toggle on one AX211 report. 7350 needed sound, camera and tablet fixes. 5285 has almost no hardware detail.</td><td>Fingerprint varies by EliteBook generation. 830 G8 needed a fingerprint fix. x360 830 G10 external monitor drops after idle or USB-C replug.</td></tr>
<tr><td>Owner-stated prices</td><td>T490s $150; X13 Gen 1 about $250 refurbished; T14s Gen 3 a couple of hundred pounds; X1 Carbon Gen 10 about $300.</td><td>None reported.</td><td>None reported. Model pages call the 840 a common cheap used laptop and the 830 a common refurbished business laptop.</td></tr></table>
<h3>ThinkPad reports</h3>
<p>Everyday reports cover the T450 ("everything works out of the box"), T470s (travel/dev laptop, no hardware details), T14 Gen 2 Intel ("a dream laptop"; screen hard to see in bright light), T14s Gen 3 ("absolutely flies"), T490s ($150 used, Omarchy runs great), T480 (three owners; dual batteries showed as one until the panel was rewritten), T420 (fingerprint works; other parts unreported), X13 (several Gen 1 owners; one praises battery, fans and keyboard), X1 Carbon (seven owners, fingerprint varies), E14 (Gen 6 "works great"; fingerprint varies by sensor), P14s (full-time use with external displays; Gen 2 wake quirk), and P1 Gen 7 (owner uses it for almost everything personally; no other hardware details). The X200 is experimental: a pre-release build installed, daily use unreported. Longer notes: {G("used-thinkpads","Used ThinkPads on Omarchy")}.</p>
<h3>Latitude reports</h3>
<p>The {L("dell-latitude-7440","Latitude 7440")} has two everyday reports and one Bluetooth quirk on Omarchy 4.0.0-1 with Intel AX211. The {L("dell-latitude-5285","Latitude 5285")} is a 2017 2-in-1; the owner says the install took about 8 minutes and it runs pretty snappy, with no component details. The {L("dell-latitude-7350-detachable","Latitude 7350 Detachable")} works after the owner's published audio, camera, display and tablet fixes; Chromium artifacts remain unresolved. No Latitude owner named a purchase price or itemized Wi-Fi.</p>
<h3>EliteBook reports</h3>
<p>The {L("hp-elitebook-840","EliteBook 840")} has reports from G3, G4, G7 and G8. Owners describe quick installs and a machine that feels much faster than Windows 11. Fingerprint support differs by generation. The {L("hp-elitebook-830","EliteBook 830")} G6 owner says battery life went from about an hour on Windows to hours on Omarchy; a G8 fingerprint reader needed extra work; an x360 830 G10 loses an external monitor after idle or USB-C replug. The {L("hp-elitebook-860-850","EliteBook 860 G9")} owner says Wi-Fi worked out of the box; a second owner likes Omarchy on both an 840 and an 850 and prefers the wider 850 screen for tiling.</p>
<h3>How to choose from these reports</h3><ul>
<li>If you want the largest set of owner reports, ThinkPads currently have more pages and more repeat owners, especially the X13, X1 Carbon and T480.</li>
<li>If you already have a used 840, 830, 860/850, 7440 or 5285, owners have those running; read the caveats on that exact page.</li>
<li>Fingerprint, Bluetooth, wake-from-sleep and external displays are the parts most often called out as needing a fix. Many other parts are still unknown.</li>
<li>Confirm generation and CPU. A T14 and a T14s are different; EliteBook fingerprint hardware changes by generation; Latitude 7350 Detachable is a tablet, not a clamshell 7440.</li></ul>
{buys(["lenovo-thinkpad-t480","lenovo-thinkpad-t490s","lenovo-thinkpad-t14s-gen-3","lenovo-thinkpad-t14-gen-2-intel","lenovo-thinkpad-t470s","lenovo-thinkpad-t450","lenovo-thinkpad-t420","lenovo-thinkpad-x13","lenovo-thinkpad-x1-carbon","lenovo-thinkpad-e14","lenovo-thinkpad-p14s","lenovo-thinkpad-p1-gen-7","dell-latitude-7440","dell-latitude-5285","dell-latitude-7350-detachable","hp-elitebook-840","hp-elitebook-830","hp-elitebook-860-850"],"These links cover the ThinkPad, Latitude and EliteBook models in this comparison that are not marked experimental. The ThinkPad X200 is left out.")}"""),
dict(slug="apple-silicon-macbooks",title="Apple Silicon MacBooks on Omarchy",
 desc="Owner reports of Omarchy on the M1 MacBook Air, M1 MacBook Pro and M3 MacBook Air, including current Works / minor-fix status from those pages.",
 related=["macbook-air-m1-2020","macbook-pro-m1-2020","macbook-air-m3"],
 body=f"""<h2>Apple Silicon MacBooks on Omarchy</h2>{NOTE}
<p>Omarchy 4.5 added native support for M-series MacBooks. The list currently has owner reports for three Apple silicon models. None of those three pages is marked Experimental. We have no owner reports yet for other M-series MacBooks.</p>
<table><tr><th>Model</th><th>Overall on the model page</th><th>Reports</th><th>What owners said</th><th>Reported issues</th></tr>
<tr><td>{L("macbook-air-m1-2020","MacBook Air (M1, 2020)")}</td><td>Works</td><td>5</td><td>Owners call it blazing fast, flawless out of the box for one DMG install, and "ridiculously smooth." One owner connected a USB-C to HDMI monitor. Distro on the page: Omarchy 4.5 (native M1).</td><td>Audio is mixed: one owner says audio works perfectly; another says the internal mic showed no input on 4.5. Wi-Fi, suspend, camera and battery life unreported.</td></tr>
<tr><td>{L("macbook-pro-m1-2020","MacBook Pro 13\" (M1, 2020)")}</td><td>Works (minor fix)</td><td>4</td><td>An ex-Apple employee says Wi-Fi (including on a plane), speakers, Apple Music and AirDrop work, and that a Studio Display works. Another owner says an older M1 MacBook Pro runs very nicely. Distro on the page: Omarchy 4.5 (native M1).</td><td>Built-in mic recorded silence until the apple_sep driver was loaded. Touch ID needed patching in an earlier post. Omarchy 4.5 installer still had a few bugs for one owner. Suspend, camera and battery unreported.</td></tr>
<tr><td>{L("macbook-air-m3","MacBook Air (M3, 2024)")}</td><td>Works (minor fixes)</td><td>7</td><td>Several owners say the install went smoothly or that Omarchy runs well; one says the Mesa driver works, though it lacks macOS polish. Distro on the page: Omarchy 4.5 (native Apple Silicon; one owner used 4.5 RC3).</td><td>Two owners could not get an external USB-C monitor working. Sleep was unreliable and power-hungry for one RC3 owner; another got reliable sleep after his own fixes. Brightness keys broken on one stock Mac15,13 install. Wi-Fi, webcam, speakers and battery runtime unreported.</td></tr></table>
<h3>M1 MacBook Air</h3>
<p>Five owners. {X("https://x.com/erikssondan/status/2118771371090096285","One")} says it feels like new and is blazing fast. {X("https://x.com/jeffreydsauer/status/2118743680228147543","Another")} called the 4.5 native installer very polished, then reported that the internal microphone was selected but showed no input ({X("https://x.com/jeffreydsauer/status/2118755981551378573","follow-up")}). {X("https://x.com/flyonthewa87725/status/2118105787398766642","A third")} says a DMG install ran flawless out of the box, including audio. {X("https://x.com/skaronis/status/2118436081796534506","A fourth")} calls Omarchy ridiculously smooth. {X("https://x.com/AyushSanj/status/2112496916898656384","A fifth")} says a USB-C to HDMI monitor works. The page status is Works, with audio marked mixed because of the mic report.</p>
<h3>M1 MacBook Pro</h3>
<p>Four owners of the 2020 13-inch M1 MacBook Pro. {X("https://x.com/twid/status/2118757257370644839","Todd Dailey")} reports Wi-Fi on a plane, speakers, Apple Music and AirDrop, and earlier showed Touch ID after patching plus a working Studio Display ({X("https://x.com/twid/status/2117425191685124541")}). {X("https://x.com/Stonekeep458291/status/2117268641561432173","Another owner")} fixed a silent built-in mic by loading the apple_sep driver in read-only mode. {X("https://x.com/g13ydson/status/2118737506124370417","A third")} installed Omarchy 4.5 after native M1 support landed; the installer still had a few bugs but finished. {X("https://x.com/jengates/status/2118904627907482096","A fourth")} says it is very nice. The page status is Works (minor fix) because of the mic and installer notes.</p>
<h3>M3 MacBook Air</h3>
<p>Seven reports. {X("https://x.com/ClockerMountain/status/2118317064767017049","One owner")} says the install went really smoothly. {X("https://x.com/RGWorldz/status/2119744344198705609","Another")} says Omarchy runs well and Mesa works, without macOS polish. The two problems that came up more than once are external monitors and sleep: {X("https://x.com/kaimi_local/status/2118080538627977252","one RC3 owner")} found sleep unreliable and an external monitor not working; {X("https://x.com/johnomarkid/status/2118860424376652136","another")} could not connect a Dell USB-C monitor. {X("https://x.com/sierracharlie24/status/2119488566585860455","A different owner")} got reliable sleep, AirDrop and AirPlay after AI-assisted fixes. {X("https://x.com/omermuneer/status/2118437118469124236","A fourth")} reports brightness keys broken on a stock Mac15,13 install. The page status is Works (minor fixes). The model page says it is a better fit for a tinkerer who mainly uses the built-in screen, and to check external-monitor status before relying on it.</p>
<h3>Reading these reports</h3><ul>
<li>These three pages are not Experimental. They are Works, Works (minor fix), and Works (minor fixes), matching the current model pages.</li>
<li>Apple silicon support is newer than the Intel Mac reports. Read the dated sources; later Omarchy releases can change mic, sleep and external-display results.</li>
<li>Intel MacBook Pros are a separate path: see {G("intel-macbooks","Old Intel MacBooks on Omarchy")}.</li>
<li>Ask whether Activation Lock is off before buying a used Apple silicon Mac (<a href="https://support.apple.com/en-us/102541">Apple: Activation Lock for Mac</a>).</li></ul>
{buys(["macbook-air-m1-2020","macbook-pro-m1-2020","macbook-air-m3"],"These links cover the three Apple silicon MacBooks that currently have owner reports on this list.")}"""),
]
