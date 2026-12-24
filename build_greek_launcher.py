#!/usr/bin/env python3
import os,subprocess,shutil,zipfile
from PIL import Image,ImageDraw,ImageFont
ROOT=os.path.expanduser('~/workspace/apk-tools');JAVA=os.path.join(ROOT,'jdk-17.0.21.1+2/bin');BT=os.path.join(ROOT,'sdk/build-tools/34.0.0');AJAR=os.path.join(ROOT,'sdk/platforms/android-34/android.jar');OUT=os.path.expanduser('~/workspace/your_files')
env=dict(os.environ);env['JAVA_HOME']=os.path.join(ROOT,'jdk-17.0.21.1+2');env['PATH']=JAVA+':'+env['PATH']
def run(c): print('+',' '.join(c));subprocess.run(c,check=True,env=env)
pkg='gr.ellinikos.launcher';work=os.path.join(ROOT,'build',pkg);shutil.rmtree(work,ignore_errors=True)
res=os.path.join(work,'res')
for d in ['mipmap-xxxhdpi','drawable-xhdpi','drawable-nodpi','values','raw']:os.makedirs(os.path.join(res,d))
def font(s):
 for p in ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']:
  if os.path.exists(p):return ImageFont.truetype(p,s)
 return ImageFont.load_default()
img=Image.new('RGB',(192,192),(5,20,55));d=ImageDraw.Draw(img);d.rounded_rectangle([12,35,180,157],28,fill=(0,110,220));d.rectangle([12,82,180,110],fill=(255,255,255));d.text((96,96),'ΕΛ',font=font(52),fill=(0,80,180),anchor='mm');img.save(os.path.join(res,'mipmap-xxxhdpi/ic_launcher.png'))
b=Image.new('RGB',(320,180),(5,20,55));d=ImageDraw.Draw(b);d.rectangle([0,70,320,110],fill=(255,255,255));d.text((160,55),'ΕΛΛΗΝΙΚΟΣ',font=font(30),fill=(255,255,255),anchor='mm');d.text((160,135),'TV LAUNCHER',font=font(28),fill=(120,200,255),anchor='mm');b.save(os.path.join(res,'drawable-xhdpi/banner.png'))

# v7.75 TEST (user 24/12: TV guide only channels the user can actually watch - provider choice Magenta/Nova/none (+both for installs that had both on, e.g. his), ERT/Digea free always, default free only, local/Cyprus/foreign and other-provider channels hidden even if old group toggles were on; provider choice clear in Settings and in guide top row; guide focus gentle dark fill + outline, no bright yellow/accent fill; categories words kept; test NOT published).
# v7.74 TEST (user 24/12 photo: TV guide categories were hidden behind one 'Όλες' chip - now visible on top in own row, words only no icons: Όλες/Αθλητικά/Ταινίες/Ειδήσεις/Παιδικά/Σειρές/Ψυχαγωγία, direct tap/OK filters channels+programmes; second row day + Όλα + groups Ελεύθερα/Τοπικά/Magenta/Nova/Κύπρος/Ξένα + reminders kept; remote up/down between rows, left/right across 16 chips; test NOT published).
# v7.73 TEST (user 24/12 correction: settings gear back at the RIGHT edge as before, NOT left; big clock moved further LEFT instead - clock block right margin 24->92dp = gear 52 + 16 gap + 24 edge, so weather/clock/seconds end 16dp clear of the gear; date width-capped clear of centre status pill; gear nav restored pre-v7.72: down -> radio/small, left -> big panel, radio/small up -> gear; test NOT published).
# v7.72 TEST (user 24/12: settings gear moved LEFT, top-left, so it no longer falls on the big clock top-right; top bar checked no overlap gear/date/version vs centre status pill vs weather/clock/seconds; gear down/right -> big panel, radio/small up -> gear kept; test NOT published).
# v7.71 TEST (user 24/12 correction: channel badge shows ONLY the channel, no provider logo/name on top; e.g. Magenta Sport 1, Novasports 1 whole on one adaptive line, never cut; dark/light plate kept; test NOT published).
# v7.70 TEST (user 24/12 photo: channel badge MAGENTA SPO... cut - now provider logo/name on top, channel below in full e.g. Magenta TV / Magenta Sport 1, Nova / Novasports 1, same logic other channels, dark/light gentle kept; test NOT published).
# v7.69 TEST (user 24/12 small changes: TV guide categories sports/movies/news/kids separate - category from EPG <category> tag when present else channel+title/desc keywords, category dialog shows programme counts for the day, picking a category filters channel list to channels that actually have that category that day; radio Iraklio Web Radio NOT pinned, placed after the middle of the station list, never first, favourites still first; test NOT published).
# v7.68 TEST (user 24/12: radio plays until user stops it or another app with sound opens, then stops itself - never two sounds; audio focus AUDIOFOCUS_GAIN requested on radio/Spaces/podcast start+resume, LOSS/TRANSIENT stops radio+Spaces/podcast, CAN_DUCK keeps playing, focus abandoned when idle; app opens via dock/library/TV guide/openUrl already stop radio+mm, silent Settings/picker keep playing; full-screen addons v7.67 kept; test NOT published). v7.67 TEST (user 24/12: opened addon/radio full screen, tidy menu, no overlap with home bars, categories wrap/fit, Back closes to home; same all big addon windows - radio/weather/news/scores/broadcasts/library/TV guide/Spaces/podcast/settings lists; small dialogs unchanged; test NOT published). v7.66 TEST (device photo v7.65: channel garbage 'SPOR FM 1 / IMAGE' stripped everywhere incl cache; smaller channel logos 72dp, teams static auto-shrink no marquee/scroll no cut; broadcasts panel ends 16dp above addon bar, addon bar directly above MiBox dock with 8dp gap, measured no overlap; radio song title 2 lines whole; Live score from ALL broadcasts, no team filter; test NOT published). v7.65 TEST (device photo v7.64: remote nav big broadcasts right->small radio, down->addon bar; radio left->broadcasts up->settings down->addon bar; visible radio all-options button; Settings first item return; channel logo light/dark choice default gentle dark text badge, soft light actual logo; focus no longer fills panel bright accent, teams/addon names readable no overlap; test NOT published). v7.64 TEST (new home mockup6: background visible, big permanent left addon default broadcasts live score big white channel logos, small permanent right default radio station/now play/stop tap expands, both selectable in Settings, addon bar small icons above MiBox dock bottom, addon panel right not covering big, no overlap measured; test NOT published). v7.63 TEST (broadcasts resilience: direct Athletiko gzip+15s+status diag, no-www/AndroidTV-UA route, r.jina.ai markdown route, permanent last-good cache migrated from any broadcastcache* key never overwritten on failure, retry every minute until success, broadcasts fetched first in own thread; test, NOT published). v7.62 TEST (user 24/12: cumulative whats-new from user old version, epigrammatic scroll, history per versionCode from v7.50 and earlier summaries; mobile user guide public page GitHub Pages vas-fdroid, settings/help QR, anonymous feedback button prefill; broadcasts fix: multiword titles without dash are matches, dayOffset up to +3 so 27/12 not dropped, data-date headings, no-heading past first row shifts next day, empty-filter fallback to programme rows, bad cache rejected/key 762, panel from structured bcList; test, NOT published). v7.61 TEST (user 24/12: broadcasts clean channel image-alt garbage, row channel logo/name first then time then teams, favourite first coloured, live minute+score LIVE and final briefly, live scores refreshed each minute; notes widget removed from home replaced by offline nameday widget, note data kept; test, NOT published). v7.60 TEST (user 24/12: broadcasts direct Athletiko no r.jina/matchmoney, cache fallback, clear empty vs source-down, 7min refresh; themes grouped compact colour/photo/festive/teams/device wallpaper, light/dark step; device wallpaper picker copy inside app + remove; feedback form baked QR prefill app+version auto; favourite team asks light/dark/no theme; test, NOT published). v7.59 TEST (user 24/12: team themes normal+dark x6 appended indices 22-33 freely selectable independent of news team, PAOK dikefalos v3 only; favourite-team choice kept, Iraklis added; sport news keyword-prioritised by chosen team, matching first then fill, RSS no team field; apply-team-theme button only on tap; holiday/feedback kept; wishes first in changelog; test, NOT published). v7.58 TEST (user 24/12: anonymous private user feedback, no personal data either side; Settings Σύστημα «💬 Πες μας τη γνώμη σου» QR screen, Google Form mechanism chosen - collect-email OFF/no sign-in/responses private/owner not shown - form link pending Google Forms connect, placeholder screen + connect-form-link-from-phone QR local form stored on TV, FEEDBACK_FORM_URL/entry prefill constants ready; «Τι νέο» v7.58 keeps holiday wishes/themes + feedback; test build, manual install, NOT published). v7.57 TEST (user 24/12: holiday themes with choice, normal+dark each since not only for him, sound on opening, holiday wishes in update «Τι νέο» if possible): 4 new image themes in Εμφάνιση — 🎄 Χριστούγεννα / 🎄 Χριστούγεννα σκοτεινό / 🎆 Πρωτοχρονιά 2027 / 🎆 Πρωτοχρονιά 2027 σκοτεινό (approved generated images, 1600x900 JPEG in assets/holiday, real photo background + readability veil, stronger on normal); short generated bell/chime sound ONLY on selecting a holiday theme (not continuous, not on every home return), Settings Εμφάνιση «🔔 Ήχος εορταστικού θέματος» ON/OFF default ON low volume, skipped while radio/Space/podcast playing; «✨ Τι νέο — v7.57» once with «Καλές γιορτές!» wishes, generic no personal names; all old themes/settings kept, indices appended so saved choices unchanged; test build, manual install, NOT published). v7.56 TEST (user 23/12 23:41 «Βάλε επιλογή όνομα βοηθού»: Settings section renamed generic «Ρύθμιση Muse» for public release; new «Όνομα βοηθού» option, default «Muse» for new installs, migration keeps «Μπουμπού» on installs that already connected a link so he does not retype it; notification title «🔔 Η <όνομα> σε θέλει»; name entered from phone by QR (optional field on the same link form, name-only send allowed) or edited on TV; centre frame/no-sound/bell/layout unchanged; Settings tidied into clean sections (user 23/12 23:45 «αχταρμάς»): Εμφάνιση / Αρχική & μπάρα / Πρόγραμμα TV & αθλητικά / Ράδιο & βιβλιοθήκη / Ρύθμιση Muse / Λογαριασμοί / Σύστημα & ενημέρωση, every old setting kept with same values/actions; «ομορφιές» (user 23/12 23:44): Muse setting rows are dark-gentle cards with soft green outline/glow, readable 21sp, pretty subtitle; notification frame dark green-charcoal gradient, soft green stroke/shadow, gentle pulse, no bright/white/childish panels; plus repeat-interval choice in «Ρύθμιση Muse» (1/2/5/10 min, default 2, off after 1min kept, 1min repeat re-shows right after switch-off); test build, manual install, NOT published). v7.55 TEST (user 23/12 23:30: written Boubou notification frame should appear CENTRE, just below the top time bar, where it is seen better; small discreet dark frame, no sound, gentle pulse, no focus/remote steal, over other apps too; v7.54 cycle kept - all off at 1min, repeat every 2min while ping pending, clear stops, bell by clock; layout v7.53 kept; test build, manual install, NOT published). v7.54 TEST (user 23/12 23:16: Boubou notification must turn off by itself after 1 minute - going into Settings for «Το είδα» does not suit him - and if Μπουμπού gets no answer on the phone, repeat every 2 minutes; cycle: small top-right frame ~14s + 🔔 by clock gently pulsing, ALL off at 1min from show start, next show 2min after previous start while ping still pending, until ping cleared remotely (answer received), 6h expiry, or «Το είδα» in Settings kept as option; remote clear now actually clears pending; test build, manual install, NOT published). v7.53 TEST (user 23/12 23:10 confirmed layout swap: big clock + radio on the RIGHT where live/upcoming broadcasts were, broadcasts on the LEFT where the big clock was; all functions kept, explicit focus links broadcasts<->radio and gear->radio; test build, manual install, NOT published). v7.52 TEST (user 23/12 23:01 Mi Box test of v7.51: notification worked but sound+presentation disliked - «τελειώνει ο αγώνας και σουτάρει τρίποντο ο Ναν και ξαφνικά γεμίζει η οθόνη»; fix: SMALL discreet top-right frame everywhere (home + other apps), gentle soft pulse so it is noticed WITHOUT sound, sound OFF by default + one-time migration forcing it off, never steals remote/focus, auto-leaves ~14s, pending stays until «Το είδα» in Settings, gentle re-show on return home (>=3min) and every 15min while pending, short text title+category only; test build, manual install, NOT published). v7.51 TEST (user 23/12 22:42 «Κάντο δοκιμαστικά μόνο σε μένα»: «Ειδοποίηση από Μπουμπού» in Settings, OFF by default for everyone, no account/link/personal data in the APK; user connects his own Drive ping-file link from his phone by QR, Launcher polls it ~every minute in the foreground service and shows only a generic «Η Μπουμπού σε θέλει» centre overlay over other apps / dialog with «Το είδα»-«Αργότερα» on home, optional sound, one notice per ping id, 6h expiry, 15min snooze; test build, manual install, NOT published). v7.50 TEST (user 23/12 12:52 Mi Box photo: VPN+internet green but Wi-Fi reddish while Wi-Fi on/connected - root cause netStateCtx read only getActiveNetwork, which is the VPN itself when VPN active, so linkKind stayed 0 and ST_LINK drew red; fix scans ALL networks for underlying Wi-Fi/Ethernet transport, green when connected, red only when no such link; test build, manual install, NOT published). v7.49 TEST (user 23/12: Πρόγραμμα TV ALL 263 EPG channels in 6 groups Ελεύθερα/Τοπικά/Magenta/Nova/Κύπρος/Ξένα parsed from epg.xml channel/display-name + explicit sets/rules, Settings group toggles + top chips Όλα+6 groups, defaults Ελεύθερα on others off, tg_magenta/tg_nova kept, dynamic EPG days cap 10, programmes indexed by channel, now-title cache per minute, cached channel/programme rows, desc truncated 500; test build, manual install, NOT published). v7.48 TEST (user 23/12 03:01 «Ναι, βάλε περιοδικό έλεγχο»: update check on every open/return home AND every 6h while Launcher stays open + on screen-on/wake; lightweight GitHub latest check only, downloads nothing until «Λήψη» tapped; dialog once per version per session, icon persists in top pill, reminder on return home until installed, no dialog over other apps; test, manual install, NOT published). v7.47 TEST (user 23/12 02:56 «Ναι, βάλε αυτόματη επιλογή VPN»: v7.46 photo showed NO VPN icon - root cause vpnAppsCtx searched requestedPermissions for BIND_VPN_SERVICE, which VPN apps never request (it is the service's android:permission); detection now queryIntentServices(android.net.VpnService) + service-permission scan fallback, manifest <queries> for it; auto-select: no/invalid selection -> first installed VPN app alphabetically by label, saved + shown in Settings as «(αυτόματα)», manual pick respected, uninstalled selection re-auto-selects, none installed hides icon; test, manual install, NOT published). v7.46 TEST (user Mi Box photo 23/12 02:50: home pill + old overlay clock pill overlapped, icons 30dp too big, yellow lock emoji, wifi glyph unclear -> ONE pill: overlay suppressed while home foreground, overlay over apps is the SAME pill component, icons 20dp, green/red only, wifi arcs redrawn upright; test build manual install, NOT published). v7.45 TEST (user 23/12 02:41): top-bar status icons no letters green/red Canvas, Settings mix, VPN picker, small clock choices; update check EVERY open + direct APK download. v7.44 EPG fix kept. v7.43 (2026-12-22: in-app update check - on start/resume, at most every 12h, public GitHub releases/latest API no key; if newer than installed, one-time dark what's-new-style dialog per version with download link to the release; silent on any failure, never stacks on the changelog). v7.42 TEST (user 20/12: update changelog message on first open after version update - dark pretty panel, basic changes/additions, OK/Back closes, once per version via changelog_seen; includes v7.41 TV Guide changes + this). v7.41 TEST (user screenshots 20/12: TV Guide top menu now has direct provider chips 📡 Όλα / 🆓 Ελεύθερα / 🟣 Magenta / 🔵 Nova - picking Magenta/Nova there enables+filters, no Settings trip needed; navigation graph fixed - ◀ from channels goes straight up to top filters from anywhere, ▶ from programme to filters, ▼ from filters returns to last list, Back steps programme->channels->filters->close, filter chips wrap, Page/Channel +/- jumps 8 rows, cursor vs selected clearly different; show details prettier - big window, left info cards with icons, right description split into spaced lines, ▲▼ scrolls it). v7.40 TEST (user 20/12: Πρόγραμμα TV add-on default in widget bar - big window, channel list ERT/Digea left + programme right, top filters day/category/provider/reminders, Magenta/Nova channels only via Settings toggles, today from now-playing with LIVE progress, OK details, reminder 2 min before as centre overlay like goal windows; EPG ext.greektv.app, category derived from channel/desc since source has no category field). v7.39 TEST (user 19/12: sports team choice in Settings - Όλες default or one popular Greek team incl. Ηρακλής/Παναιτωλικός/Βόλος/Λεβαδειακός/Κηφισιά/Πανσερραϊκός/ΑΕΛ; filters live scores, broadcasts panel/list, sports news and goal alerts; general news unchanged). v7.38 TEST (user screenshot 19/12: tapping Magenta EPG title showed system «Δεν υπάρχει εφαρμογή που μπορεί να διαχειριστεί αυτήν την ενέργεια» - Greek EPG/APP items carried a website URL and openLibraryItem fired ACTION_VIEW at it, no browser on Mi Box; now Greek providers Magenta TV/EON/ERTFLIX skip the URL and launch the app package directly, and generic URL open is resolve-checked first so that system message can never appear; cache libXmasCache738). v7.37 TEST (user idea 19/12: Greek titles from public EPG ext.greektv.app in seasonal filter - Magenta Cinema/Novacinema/ERT movies with date/time/channel + plot, zone photo since EPG has no posters, Novacinema2 evening Christmas zone included; cache libXmasCache738). v7.36 TEST (user 19/12: Greek platforms details like foreign - poster/photo + plot/description on Magenta/Nova/ERTFLIX cards, public promo images, info window same as foreign titles; fresh cache libXmasCache738). v7.35 TEST (user 19/12 screenshot: 🎄 showed only ERTFLIX/Magenta cards, foreign providers missing): cards-only theme list no longer blocks reload (early-return/panel-force check real titles, not non-empty), justWatchXmas retried 3x on empty/429, fresh cache key libXmasCache735, open library panel rebuilds live when load finishes. v7.34 TEST (user 19/12): seasonal theme chip in Library all year - 🎄 Χριστούγεννα 1/12-8/1 unchanged, after 8/1 channel cards (Magenta/Nova/ERTFLIX, installed only) stay with general seasonal themes (❄️ Χειμώνας/🌸 Άνοιξη/☀️ Καλοκαίρι/🍂 Φθινόπωρο) + themed JustWatch GR titles per provider, YouTube still excluded from theme filter, cache key per theme (xmas keeps v7.33 key). v7.33 TEST (user 19/12 screenshots): Christmas filter fix - per-provider JustWatch GR queries (Christmas/Santa) matched on Greek+original title so Prime Video festive titles actually appear (combined query was Netflix-dominated and Greek titles like «Θαύμα στο Μανχάταν» missed the keyword filter); YouTube removed from the festive filter at user request; providers with no festive titles are hidden in 🎄 mode instead of showing «0 τίτλοι» empty message; xmas titles cached (libXmasCache733) and library reloads if xmas not loaded yet. v7.32 TEST (user 19/12): Christmas section in Library (🎄 Χριστούγεννα chip until 8/1/2027, JustWatch GR search Christmas/Χριστούγεννα/Santa filtered to festive titles on installed apps, one poster per title + provider logos; channel cards Magenta Cinema Christmas/Novacinema2 Christmas/ERTFLIX Χριστούγεννα Μαζί+Μαγικές Γιορτές when installed, OK opens app). v7.31 TEST (user 18/12): dock focus clearer - selected tile smoothly scales ~15% with white frame, elevation and app-name pill shown only while focused (logos-only otherwise), neighbours do not move (visual scale only, clipping off on dock/widget rows); widget cards scale 12% on focus. v7.30 TEST (user 18/12): Split TV tile in the bottom dock (gr.vas.splittv) - added once to the saved dock (dockver 32, removal respected), survives sanitize even when not installed (tap shows not-installed message), own split-screen icon when the app icon is unavailable, movable/removable like every dock tile. v7.29 TEST (user 18/12): Iraklio Web Radio moved to LAST pinned station (still pinned for Kick path; favourite it to bring it up). v7.28 TEST (user 17/12): Spaces list auto-refreshes every 2.5 min while the Spaces panel is open (and on the home Spaces card), in the background - playing Space/radio/podcast audio untouched, previous list kept if a refresh comes back empty, selection follows the same host, subtle «ενημερώθηκε HH:mm» line; player pinned («καρφωμένος»): now-playing bar fixed at the bottom of the home screen and at the top of panels, outside every scrolling list, so scrolling never loses it. v7.27 (user Mi Box photo 17/12 06:15): broadcasts sport icons - water polo no longer defaults to football, source emoji preserved/merged across Athletiko+matchmoney, explicit sport/competition classification for football/basketball/volleyball/water polo/handball/futsal/tennis and other sports, unknown = trophy not football, broadcast cache invalidated. v7.26 (user Mi Box photo 17/12 06:07): broadcasts date fix - removed morning->evening day increment that labelled Thursday matches Friday, explicit Greek date headings, matchmoney Athens date, old broadcast cache invalidated, one-time +24h reminder repair, full-list one-line marquee rows. v7.25 (user 17/12): satellite screensaver - idle options OFF/5/90/180 min in Settings (default OFF, warning: hides matches while shown), fullscreen EUMETSAT Greece+neighbours cloud animation refreshed every 10 min while shown, radio/Space/podcast audio keeps playing untouched, any key/touch exits and restarts idle timer. v7.24 (user 17/12): weather satellite option (EUMETSAT MTG GeoColour, Greece+neighbours, last-hour cloud animation, day natural/night IR, light: 6 frames 1024px only on open, not wallpaper). v7.23 (user 17/12): podcast channel rows show latest episode date «νεότερο dd/MM/yyyy» like phone, episode rows date dd/MM/yyyy; playback path untouched. v7.22 (user 17/12): library one poster per title across providers (grouped, all provider logos on card), OK/click = info window Greek description + provider logo buttons open app/title; year zero-strip bug fixed, cache libCache76. v7.21 podcast channels newest-episode first. v7.20 (user 16/12 20:42-20:45): broadcasts panel row = very small TV icon for live (no red dot, no LIVE word eating space), TEAMS first and FIXED, rest (minute/score/channel or time/channel) marquee-scrolls only if it does not fit, one line per match. v7.19 (user 16/12 20:34-20:35): broadcasts panel each match ONE single line, long lines marquee-scroll horizontally (5 separate single-line marquee TextViews instead of one wrapping multi-line TextView; live top, upcoming below, finished/shows excluded, static panel, full list on OK unchanged). v7.18 (user 16/12 20:29 «Fysika»): broadcasts filter FIX - Athletiko titles join teams with DOUBLE SPACE, no dash («Παναθηναϊκός  Ερυθρός Αστέρας»), so v7.17 dash-only match test rejected every real match -> «Κανένας αγώνας τώρα»; now double-space counts as match separator and is normalised to « – » for display, cache-line test permissive (show-words excluded, multiword teams kept), matchmoney daily programme NEW format parsed (HH:mm+emoji Teams - Teams (Comp)Channel, pipe table gone - second source was returning 0, incl. Στεάουα-ΠΑΟ πόλο missing from Athletiko). Shows still excluded. v7.17 (user 16/12 17:27-17:32): broadcasts MATCHES ONLY, no shows (BACK2ΜΠΑΚ etc. filtered at parse + old cache); broadcasts tile starts HIGHER with a clear gap from radio tile; Settings button is a small gear only. v7.16 (user 16/12 17:10): podcast playback REVERTED to v7.12 proven path exactly (v7.13 audio-attributes/focus/aux/wake/UA-header setDataSource broke playback on Mi Box, toast «Δεν έπαιξε»); broadcasts panel STATIC no auto-scroll/cycling, live on top, upcoming below, finished excluded, full list on OK. v7.15 (user 16/12 16:50-16:55): Spaces now-playing line shows @host + topic/title + listener count in larger letters with gentle blink; Spaces panel header tidier/compact (smaller title/subtitle/padding, short subtitle), top now-playing line gently pulses/blinks while playing (stops on pause/stop/close);  dock ONLY logos/banners, NO name text underneath («μόνο τα σήματα»), shorter tiles, name only in long-OK menu/contentDescription; Spaces search by @user (check live now, play, add favourite persisted + notification when they go live, checked ~every 3 min while launcher open) and by #hashtag/keyword (related live Spaces, play/favourite). Spaces audio CONFIRMED playing Mi Box v7.14 - WebView+hls.js path preserved exactly. v7.14 (user 16/12 16:42-16:44): Επόμενες μεταδόσεις panel letters noticeably larger (title 11->14sp, body 11->15sp, badge/chevron bigger, panel 420x164 -> 440x186, 5 lines) and panel moved LOWER (top 72->100dp); LIVE matches pinned at very top, upcoming below; if many do not fit, upcoming cycle in remaining slots every ~12s (pauses when panel focused), OK still opens full list. v7.13 (user test v7.12): Spaces audio via hidden WebView+hls.js (proven standalone X Greek Spaces path; native MediaPlayer AND MediaCodec AAC both gave no sound on Mi Box) + plain Greek stage diagnostics in panel; podcast clean MediaPlayer (audio attributes/focus, aux effect 0, wake mode, UA header) for muffling; podcast long titles marquee; add-on widget cards live/rotating (news/sport headlines, live score, weather, library title+poster, spaces live hosts, podcast favs) pausing when focused; dock auto-scroll REMOVED + dock info line removed (user: scrolling only inside add-on tiles, dock fixed manual D-pad only, logo/banner+name once, clean). v7.12 Spaces playback fix (own HLS AAC segment decoder - Mi Box MediaPlayer stopped HLS almost immediately; onPause no longer kills radio/Spaces/podcast, only opening an app stops), dock smaller tiles+info line+auto-scroll, podcast categories w/ icons, search button «Αναζήτηση», episodes newest-first, elapsed/total+progress, podcast tile artwork/remaining/pause. v7.11 Multimedia cards (optional, not default): Ελληνικά Spaces (fetchaspace scan + guest AudioSpaceById + HLS, favs first, zapping) + Ελληνικά Podcast (iTunes Search no-key + RSS, search/favs/episodes/seek/resume), mutual exclusion with radio, auto-stop on app open. v7.10 Now-playing title pill shorter height, title vertically centred, letters 20sp single-line, long titles marquee-scroll slowly (no shrink/ellipsize), pill fit-to-title capped at panel width, white<->black blink kept (user agreed 16/12). v7.9 Now-playing title pill fits title length (wrap_content, not full width), DARKER shade + light stroke/shadow so white<->black blink letters stay distinct, letters bigger 18sp (user 16/12: frame disliked, letters too small). v7.8 Now-playing title blink alternates WHITE<->BLACK (bold larger, light pill+shadow so black phase readable, smooth, stops on empty/stop); pinned Sfera 94.4/96.6/98.7/98.9 + Easy 80s/Classic/97.2 + Arion Laikos/Στιγμές/Radio/Kids/Christmas (streams verified live 16/12; Sfera Kids/Mix/Trap/Λαϊκά have no public stable stream - Soundis token API - not added); any pinned station removable via long-OK (persisted hidden list) and restorable from Settings «Επαναφορά καρφωμένων σταθμών». v7.7 Radio now-playing song title bold+larger (15sp) with gentle alpha pulse (eye-friendly, stops on empty/stop, 2-line reserved space, no layout jump). v7.6 Radio now-playing restored via single-connection local ICY proxy (title parsed from the playing stream itself, diagnostics on separate tiny line); library compact (no big headers, smaller provider icons, bigger panel); radio custom categories + change station category (persisted), category counts in small letters, station list always opens on Όλα, favourites persisted fully and merged back if source drops them; Iraklio Web Radio pinned via Kick audio-only HLS. v7.5 Sfera multi-strategy decode (MediaExtractor, ADTS-header+software decoder, raw) with no-audio watchdog + plain diagnostics in radio UI; radio robust dedupe (accent/core-name/stream-mount), station search by name/number, categories from radio-browser tags; Library All/Movies/Series + provider filter with small app icons, per-type JustWatch queries (30+30) expanded per provider. v7.4 Sfera decoder v2 (no parallel now-playing connection while playing - live24 single-connection, AudioTrack.Builder+media attrs, http fallback, proper codec drain/offset/timestamps) + radio 200 Greek stations (was 80; MP3-only directory filter so they play on Mi Box, lastcheckok, dedupe; Sfera AAC pinned) + Library widget movable (unpinned: saved order respected, long-press Move works, Add appends) ; v7.3 Sfera 102.2 plays via built-in AAC (ADTS) decoder MediaCodec+AudioTrack (Mi Box MediaPlayer would not play its raw AAC stream though verified live; no MP3 alternative exists) + Netflix deep-link fixed to https://www.netflix.com/title/<id>?source=30 explicit MainActivity/LEANBACK (source as extra / nflx scheme landed on Netflix home on device 16/12); v7.2 Library fixes: strict provider matching + dedupe by package (COSMOTE/Magenta twin + Alpha file-manager false positive gone, icons match), JustWatch titles cached 3h + retry, never overwrite Netflix titles with APP-only cards on 429/empty; pinned Sfera 102.2/80s never dropped, retry once (Sfera stream verified live 16/12 AAC 128k); v7.1 Discreet transparent clock (small, see-through pill, shadow text) home+overlay so app menus show behind; Netflix deep-link via nflx://www.netflix.com/title/<id> (https opened app home); pinned radio Sfera 102.2 (https AAC) + 3 verified Greek 80s stations at front (after favourites); v7.0 Library pinned FIRST in bar on every load + forced ON once (v6.9 one-time flag could leave it absent/OFF); radio auto-stops when opening any app (launchPkg/library deep-link/openUrl/onPause); v6.9 Radio full station name (wraps, no cut) + controls row BELOW name; library FIRST card in bar + bar scroll reset to start so it is visible; v6.8 Radio no-overlap adaptive width, favourites-first resort+station list, sleep timer, now-playing 25s refresh+station guard, dead-station filter (MP3/AAC,lastcheckok,no FLAC/token/dup) + auto-skip; library forced visible 2nd in bar; v6.7 Library as widget in news/weather bar, click expands info panel (JustWatch query sortBy type + poster {format} fixed, description+IMDb, broader installed-app detection); radio under clock, logo fallback initials+homepage favicon, favourites (heart, first), last station restored by name, now-playing ICY StreamTitle; v6.6 Library (new/popular movies+series ONLY from installed streaming apps, JustWatch GR, deep-link into the app title) + small radio player (logo+name, scroll prev/next, play/stop, settings ON/OFF, default OFF); v6.5 Top-center clock/VPN visible on home (in-activity pill, no overlay permission needed) + overlay in apps with one-time permission prompt; v6.4 Period/scorer/broadcast alerts + blink + top-center clock/VPN overlay; v6.3 Goal/final overlay top-left above all apps, ON/OFF in Settings, auto-dismiss 12s; v6.2 Live score all-teams fix (today only, live/upcoming/finished order, 30 rows, no stale one-team list under all-teams); v6.1 Radio widget/feature removed entirely (widget, settings entry, saved order cleaned); v6.0 TV Hub widget/feature removed entirely (widget, settings entry, saved order cleaned); v5.9 app/widget Move menu no longer closes on long-press OK release; v5.8 TV Hub D-pad navigation removed (dark/loading kept); v5.7 TV Hub blank-dark visibility timeout + idempotent dark script; v5.6 TV Hub D-pad spatial navigation; v5.5 Simkl client_id via phone QR/local form + TV Hub dark; v5.4 Simkl QR connect; v5.3 scenic wallpapers (procedural, dark/eye-friendly, no external assets)
import random,math
def lerp(a,b,t):return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
def sky(d,W,H,top,mid,bot):
 for y in range(H):
  t=y/H;c=lerp(top,mid,t*2) if t<0.5 else lerp(mid,bot,(t-0.5)*2);d.line([(0,y),(W,y)],fill=c)
def stars(d,W,H,n,seed):
 r=random.Random(seed)
 for _ in range(n):
  x,y=r.randrange(W),r.randrange(int(H*0.55));s=r.choice([1,1,2]);d.ellipse([x,y,x+s,y+s],fill=(220,230,245))
def ridge(d,W,H,base,amp,col,seed):
 r=random.Random(seed);pts=[(0,H)]
 for x in range(0,W+40,40):pts.append((x,base+int(math.sin(x/140+seed)*amp)+r.randrange(-18,18)))
 pts.append((W,H));d.polygon(pts,fill=col)
def scenic(idx):
 W,H=1280,720;im=Image.new('RGB',(W,H));d=ImageDraw.Draw(im,'RGBA')
 if idx==1: # Aegean sunset
  sky(d,W,H,(27,16,53),(122,46,90),(232,106,74));d.ellipse([520,250,760,490],fill=(255,190,110));d.rectangle([0,470,W,H],fill=(18,38,63))
  for i in range(60):y=485+i*4;d.line([(560-i*3,y),(720+i*3,y)],fill=(255,170,100,120))
  ridge(d,W,H,470,26,(10,18,36),3)
 elif idx==2: # Chios sea
  sky(d,W,H,(4,30,51),(7,89,133),(14,116,144));stars(d,W,H,90,7);d.ellipse([1020,70,1110,160],fill=(235,242,250));d.rectangle([0,430,W,H],fill=(6,47,74))
  for i in range(70):
   y=450+i*4;d.line([(0,y),(W,y)],fill=(125,211,252,28))
  ridge(d,W,H,430,34,(4,24,40),5)
 elif idx==3: # mountain night
  sky(d,W,H,(2,6,23),(15,36,64),(30,58,95));stars(d,W,H,220,11);d.ellipse([150,70,240,160],fill=(226,232,240))
  ridge(d,W,H,360,90,(15,35,60),13);ridge(d,W,H,500,70,(7,20,38),17);ridge(d,W,H,610,45,(3,10,22),19)
 elif idx==4: # forest fog
  sky(d,W,H,(4,21,14),(11,46,31),(20,83,45))
  r=random.Random(23)
  for layer,(base,hgt,col) in enumerate([(520,260,(8,40,26)),(600,300,(5,28,18)),(690,340,(3,17,11))]):
   for x in range(-40,W+40,46):
    hh=hgt+r.randrange(-50,60);d.polygon([(x,base),(x+30,base-hh),(x+60,base)],fill=col);d.rectangle([x+26,base-8,x+34,base+40],fill=col)
   d.rectangle([0,base-120,W,base-40],fill=(200,230,210,26))
 elif idx==5: # city night
  sky(d,W,H,(5,8,22),(16,26,58),(30,42,90));stars(d,W,H,140,29);d.ellipse([1080,60,1160,140],fill=(226,232,240))
  r=random.Random(31);x=0
  while x<W:
   bw=r.randrange(70,150);bh=r.randrange(220,470);d.rectangle([x,H-bh,x+bw,H],fill=(6,10,26))
   for wy in range(H-bh+24,H-24,34):
    for wx in range(x+14,x+bw-14,30):
     if r.random()<0.45:d.rectangle([wx,wy,wx+13,wy+18],fill=(255,196,86,210))
   x+=bw+8
 else: # stadium lights
  sky(d,W,H,(3,19,10),(6,78,43),(11,122,67));stars(d,W,H,60,37)
  for cx in [180,640,1100]:
   d.polygon([(cx,120),(cx-260,560),(cx+260,560)],fill=(255,255,220,34));d.ellipse([cx-55,80,cx+55,140],fill=(240,249,255))
  d.rectangle([0,560,W,H],fill=(5,46,27))
  for i in range(9):d.line([(i*160,720),(640+(i-4)*90,560)],fill=(220,252,231,70),width=3)
  d.ellipse([440,600,840,700],outline=(220,252,231,120),width=4)
 # soft dark veil for readability / eyes
 veil=Image.new('RGBA',(W,H),(0,0,0,58));im=Image.alpha_composite(im.convert('RGBA'),veil).convert('RGB')
 im.save(os.path.join(res,'drawable-nodpi',f'wall{idx}.png'))
for _i in range(1,7):scenic(_i)
# v7.57 holiday theme images (approved previews, stored in repo)
for _i in range(7,11):
 _src=os.path.join(os.path.dirname(os.path.abspath(__file__)),'assets','holiday',f'wall{_i}.jpg')
 assert os.path.exists(_src),_src
 shutil.copy(_src,os.path.join(res,'drawable-nodpi',f'wall{_i}.jpg'))
for _i in range(11,23):
 _src=os.path.join(os.path.dirname(os.path.abspath(__file__)),'assets','teams',f'wall{_i}.jpg')
 assert os.path.exists(_src),_src
 shutil.copy(_src,os.path.join(res,'drawable-nodpi',f'wall{_i}.jpg'))
# v7.57 short generated holiday sounds (synthesised bells/chimes,
# no copyrighted music): Christmas soft bells, New Year chime.
import math as _math,struct as _struct,wave as _wave
def _holiday_wav(name,notes):
 sr=22050;dur=2.2;n=int(sr*dur);buf=[0.0]*n
 for start,freq in notes:
  s0=int(start*sr)
  for j in range(n-s0):
   t=j/sr;env=_math.exp(-3.2*t)
   buf[s0+j]+=env*(0.55*_math.sin(2*_math.pi*freq*t)+0.25*_math.sin(2*_math.pi*freq*2*t)+0.10*_math.sin(2*_math.pi*freq*3.01*t))
 peak=max(0.001,max(abs(x) for x in buf));scale=0.5/peak
 with _wave.open(os.path.join(res,'raw',name),'wb') as w:
  w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr)
  w.writeframes(b''.join(_struct.pack('<h',int(max(-1,min(1,x*scale))*32767)) for x in buf))
_holiday_wav('holiday_xmas.wav',[(0.0,659.25),(0.22,783.99),(0.44,987.77),(0.66,1318.51)])
_holiday_wav('holiday_newyear.wav',[(0.0,523.25),(0.20,659.25),(0.40,783.99),(0.60,1046.50),(0.95,1567.98)])

open(os.path.join(res,'values/strings.xml'),'w').write('<?xml version="1.0" encoding="utf-8"?>\n<resources><string name="app_name">Ελληνικός TV Launcher</string></resources>\n')
manifest=f'''<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="{pkg}" android:versionCode="127" android:versionName="7.75">
<uses-sdk android:minSdkVersion="21" android:targetSdkVersion="28"/>
<uses-permission android:name="android.permission.INTERNET"/><uses-permission android:name="android.permission.ACCESS_NETWORK_STATE"/><uses-permission android:name="android.permission.GET_ACCOUNTS"/><uses-permission android:name="android.permission.READ_CALENDAR"/><uses-permission android:name="android.permission.WRITE_CALENDAR"/><uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION"/><uses-permission android:name="android.permission.ACCESS_FINE_LOCATION"/><uses-permission android:name="android.permission.POST_NOTIFICATIONS"/><uses-permission android:name="android.permission.SCHEDULE_EXACT_ALARM"/><uses-permission android:name="android.permission.VIBRATE"/><uses-permission android:name="android.permission.RECEIVE_BOOT_COMPLETED"/><uses-permission android:name="android.permission.KILL_BACKGROUND_PROCESSES"/><uses-permission android:name="android.permission.SYSTEM_ALERT_WINDOW"/><uses-permission android:name="android.permission.FOREGROUND_SERVICE"/><uses-permission android:name="android.permission.BLUETOOTH"/><uses-permission android:name="android.permission.REQUEST_INSTALL_PACKAGES"/>
<queries><intent><action android:name="android.net.VpnService"/></intent><intent><action android:name="android.intent.action.MAIN"/><category android:name="android.intent.category.HOME"/></intent><intent><action android:name="android.intent.action.MAIN"/><category android:name="android.intent.category.LAUNCHER"/></intent><intent><action android:name="android.intent.action.MAIN"/><category android:name="android.intent.category.LEANBACK_LAUNCHER"/></intent></queries>
<uses-feature android:name="android.software.leanback" android:required="false"/><uses-feature android:name="android.hardware.touchscreen" android:required="false"/>
<application android:label="@string/app_name" android:icon="@mipmap/ic_launcher" android:banner="@drawable/banner" android:usesCleartextTraffic="true" android:hardwareAccelerated="true" android:theme="@android:style/Theme.NoTitleBar.Fullscreen">
<activity android:name=".MainActivity" android:label="@string/app_name" android:exported="true" android:launchMode="singleTask" android:clearTaskOnLaunch="true" android:stateNotNeeded="true" android:excludeFromRecents="true" android:taskAffinity="" android:screenOrientation="landscape" android:configChanges="orientation|screenSize|keyboardHidden">
<intent-filter android:priority="1000"><action android:name="android.intent.action.MAIN"/><category android:name="android.intent.category.HOME"/><category android:name="android.intent.category.DEFAULT"/><category android:name="android.intent.category.MONKEY"/></intent-filter>
<intent-filter><action android:name="android.intent.action.MAIN"/><category android:name="android.intent.category.LAUNCHER"/><category android:name="android.intent.category.LEANBACK_LAUNCHER"/></intent-filter>
</activity>
<service android:name=".MainActivity$MailListener" android:exported="true" android:label="Email ειδοποιήσεις" android:permission="android.permission.BIND_NOTIFICATION_LISTENER_SERVICE">
<intent-filter><action android:name="android.service.notification.NotificationListenerService"/></intent-filter>
</service>
<service android:name=".MainActivity$GoalOverlayService" android:exported="false"/>
<provider android:name=".MainActivity$UpdateProvider" android:authorities="gr.ellinikos.launcher.updateprovider" android:exported="true" android:grantUriPermissions="true"/>
<receiver android:name=".MainActivity$ReminderReceiver" android:exported="false">
<intent-filter><action android:name="android.intent.action.BOOT_COMPLETED"/></intent-filter>
</receiver></application></manifest>'''
open(os.path.join(work,'AndroidManifest.xml'),'w').write(manifest)
srcdir=os.path.join(work,'src',*pkg.split('.'));os.makedirs(srcdir)
java=r'''package gr.ellinikos.launcher;
import android.app.*;import android.content.*;import android.content.pm.*;import android.graphics.*;import android.graphics.drawable.*;import android.net.Uri;import android.net.ConnectivityManager;import android.net.Network;import android.net.NetworkCapabilities;import android.net.NetworkInfo;import android.os.*;import android.view.*;import android.view.animation.*;import android.widget.*;import android.accounts.*;import android.database.Cursor;import android.provider.CalendarContract;import android.location.*;import android.webkit.*;import android.service.notification.*;import android.media.*;import android.text.*;import android.text.style.*;
import java.io.*;import java.net.*;import java.text.*;import java.util.*;import org.json.*;
public class MainActivity extends Activity{
 SharedPreferences sp; boolean dark=true;
 TextView clock,clockSec,clockWeather,topLine,topClock;
 LinearLayout topBar; StatusIcon[] stIcons=new StatusIcon[8]; static volatile boolean homeForeground=false; long stLastAt=0; List<String[]> vpnAppsCache=null; long vpnAppsAt=0;
 TextView wNews,wNote,wCal,wMem,wScore,wWeather,wSportNews,wRemind;
 LinearLayout bcLines; LinearLayout[] bcRowViews=new LinearLayout[8]; TextView[] bcIconViews=new TextView[8]; TextView[] bcTeamViews=new TextView[8]; TextView[] bcRestViews=new TextView[8]; TextView[] bcChanViews=new TextView[8]; LinearLayout[] bcBadgeViews=new LinearLayout[8]; // v7.71 badge = channel only
 List<NewsItem> newsList=new ArrayList<>(),sportList=new ArrayList<>(),scoreList=new ArrayList<>();
 List<BcItem> bcList=new ArrayList<>();
 String fullNews="Φόρτωση…",fullScores="Φόρτωση…",fullGoogle="Φόρτωση…",fullWeather="Φόρτωση…",fullSportNews="Φόρτωση…",fullBroadcasts="Φόρτωση μεταδόσεων…";
 String[][] cities={{"Αθήνα","37.98","23.72"},{"Θεσσαλονίκη","40.64","22.94"},{"Πάτρα","38.25","21.73"},{"Ηράκλειο","35.34","25.18"},{"Λάρισα","39.64","22.42"},{"Βόλος","39.36","22.94"},{"Ιωάννινα","39.67","20.85"},{"Χίος","38.37","26.14"},{"Ρόδος","36.43","28.22"},{"Κέρκυρα","39.62","19.92"}};
 String[] teams={"Όλες","Παναθηναϊκός","Ολυμπιακός","ΑΕΚ","ΠΑΟΚ","Άρης","Ηρακλής","ΟΦΗ","Ατρόμητος","Αστέρας Τρίπολης"};
 String[] sports={"Όλα","Ποδόσφαιρο","Μπάσκετ","Βόλεϊ"};
 LinearLayout radioPanel; TextView radioName,radioNow,radioDiagView,radioInitials,wLibrary; ImageView radioLogo; Button radioPlayBtn,radioFavBtn,radioSleepBtn; long sleepUntilMs=0; int radioFailStreak=0; boolean nowLoop=false; Handler sleepHandler=new Handler(Looper.getMainLooper()); Runnable sleepRun=null;
 String radioNowTitle="",radioDiag=""; int radioGen=0,radioPlayGen=0,libProvCount=0;
 Handler radioPulseHandler=new Handler(Looper.getMainLooper()); Runnable radioPulseRun=null; boolean radioPulseDim=false; String libProvNames=""; List<String[]> libProviders=new ArrayList<>();
 android.media.MediaPlayer radioPlayer=null; boolean radioPlaying=false; int stationIdx=0;
 volatile ServerSocket proxyServer=null; volatile Socket proxyClient=null; volatile HttpURLConnection proxyUp=null;
 volatile boolean aacStop=false; volatile HttpURLConnection aacConn=null; volatile android.media.AudioTrack aacTrack=null;
 List<String[]> stations=new ArrayList<>(),libItems=new ArrayList<>(),libXmas=new ArrayList<>(); Runnable libPanelRebuild=null;
 LinearLayout dockView; HorizontalScrollView dockScroll; String moveId=null; long suppressLaunchUntil=0; List<ResolveInfo> appsCache=null;
 LinearLayout widgetRow; HorizontalScrollView widgetScroll; String moveWidgetId=null; long okDownAt=0; boolean okLongFired=false;
 // v7.28 (user 17/12): player pinned («καρφωμένος») - a fixed
 // now-playing bar on the home screen (bottom, over the footer
 // line) and at the top of panels, OUTSIDE every ScrollView,
 // so scrolling a list never loses what is playing. Display
 // only, never focusable: D-pad model and audio paths unchanged.
 TextView pinnedHome=null; List<TextView> pinnedBars=new ArrayList<>();
 String pinnedPlayerLabel(){
  if(mmPlaying){
   String base=(mmPaused?"⏸ ":"🔴 ")+(mmKind.equals("space")?"𝕏 Space ":"🎙️ ")+mmTitle;
   if(mmKind.equals("space")){
    for(String[] sp2:mmSpaces)
     if(mmTitle.equals("@"+sp2[1])){
      if(!sp2[5].isEmpty())mmSpaceTopic=sp2[5];
      if(!sp2[4].isEmpty())mmSpaceListeners=sp2[4];}
    if(!mmSpaceTopic.isEmpty())base+=" · "+mmSpaceTopic;
    if(!mmSpaceListeners.isEmpty())base+=" · 👥 "+mmSpaceListeners;
   }
   if(mmKind.equals("pod")&&mmPlayer!=null){
    try{base+=" · "+mmFmtTime(mmPlayer.getCurrentPosition())
     +" / "+mmFmtTime(mmPlayer.getDuration());}catch(Exception e){}}
   return base;
  }
  if(radioPlaying&&!stations.isEmpty()&&stationIdx<stations.size()){
   String base="🔴 📻 "+stations.get(stationIdx)[0];
   if(radioNowTitle!=null&&!radioNowTitle.isEmpty())
    base+=" · ♪ "+radioNowTitle.replace("🔴","").trim();
   return base;
  }
  return "";
 }
 void updatePinnedPlayer(){
  String label=pinnedPlayerLabel();
  if(pinnedHome!=null){
   pinnedHome.setText(label);
   pinnedHome.setVisibility(label.isEmpty()?View.GONE:View.VISIBLE);
   pinnedHome.setSelected(!label.isEmpty());
  }
  while(pinnedBars.size()>12)pinnedBars.remove(0);
  for(int i=pinnedBars.size()-1;i>=0;i--){
   TextView b=pinnedBars.get(i);
   b.setText(label);
   b.setVisibility(label.isEmpty()?View.GONE:View.VISIBLE);
   b.setSelected(!label.isEmpty());
  }
 }
 // pinned bar for a panel root: added OUTSIDE the scrolling
 // list; registered so ticks keep it current while panel open
 void addPinnedBar(LinearLayout root){
  TextView b=tv("",16,true,dark?Color.argb(245,248,251,255):fg());
  b.setPadding(dp(14),dp(7),dp(14),dp(7));b.setGravity(Gravity.CENTER_VERTICAL);
  b.setBackground(glass(false));b.setFocusable(false);b.setClickable(false);
  makeMarquee(b);
  String label=pinnedPlayerLabel();b.setText(label);
  b.setVisibility(label.isEmpty()?View.GONE:View.VISIBLE);
  LinearLayout.LayoutParams bp=new LinearLayout.LayoutParams(-1,-2);
  bp.setMargins(0,dp(6),0,dp(8));root.addView(b,bp);
  pinnedBars.add(b);
 }
 long lastKeyAt=0; // v7.13: dock NEVER auto-scrolls (user correction) - manual D-pad only
 // v7.26 (user 17/12): satellite screensaver. Idle options
 // OFF/5/90/180 min (Settings, default OFF). Fullscreen EUMETSAT
 // Greece+neighbours cloud animation; radio/Space/podcast audio
 // is NEVER touched, so it keeps playing underneath. Any key or
 // touch exits and restarts the idle timer. Warning in Settings:
 // while it shows, the matches panel is hidden.
 Handler saverHandler=new Handler(Looper.getMainLooper());
 Runnable saverRun=null,saverAnim=null,saverReload=null;
 boolean saverOn=false,saverResumed=false; Dialog saverDialog=null;
 int saverMin(){int m=sp==null?0:sp.getInt("satsaver_min",0);
  return (m==5||m==90||m==180)?m:0;}
 String saverLabel(){int m=saverMin();
  return m==0?"OFF":"μετά από "+m+" λεπτά αδράνειας";}
 void pokeSaver(){
  if(saverRun!=null)saverHandler.removeCallbacks(saverRun);
  if(saverOn||!saverResumed||isFinishing())return;
  int m=saverMin();if(m<=0)return;
  saverRun=()->showSaver();
  saverHandler.postDelayed(saverRun,m*60000L);
 }
 String saverNowPlaying(){
  try{
   if(radioPlaying&&stations.size()>stationIdx)
    return "📻 "+stations.get(stationIdx)[0]
     +(radioNowTitle.isEmpty()?"":" · "+radioNowTitle);
   if(mmPlaying&&!mmPaused&&!mmTitle.isEmpty())
    return (mmKind.equals("space")?"𝕏 ":"🎙 ")+mmTitle;
  }catch(Exception e){}
  return "";
 }
 void hideSaver(boolean restart){
  saverOn=false;
  if(saverAnim!=null)saverHandler.removeCallbacks(saverAnim);
  if(saverReload!=null)saverHandler.removeCallbacks(saverReload);
  saverAnim=null;saverReload=null;
  if(saverDialog!=null){try{saverDialog.dismiss();}catch(Exception e){}
   saverDialog=null;}
  if(restart)pokeSaver();
 }
 void showSaver(){
  if(saverOn||!saverResumed||isFinishing())return;
  saverOn=true;
  final Dialog d=new Dialog(this,
   android.R.style.Theme_Black_NoTitleBar_Fullscreen);
  saverDialog=d;
  d.setCancelable(false);
  FrameLayout root=new FrameLayout(this);
  root.setBackgroundColor(Color.BLACK);
  final ImageView img=new ImageView(this);
  img.setScaleType(ImageView.ScaleType.FIT_CENTER);
  root.addView(img,new FrameLayout.LayoutParams(-1,-1));
  final TextView cap=tv("🛰 Δορυφόρος — Ελλάδα και γύρω"
   +"  ·  φόρτωση…",16,false,Color.argb(215,220,232,245));
  cap.setPadding(dp(22),dp(10),dp(22),dp(12));
  cap.setShadowLayer(5f,0f,1f,Color.argb(220,0,0,0));
  FrameLayout.LayoutParams cp=new FrameLayout.LayoutParams(-1,-2);
  cp.gravity=Gravity.BOTTOM;root.addView(cap,cp);
  final TextView clk=tv("",34,true,Color.argb(225,240,246,252));
  clk.setShadowLayer(6f,0f,1f,Color.argb(220,0,0,0));
  clk.setPadding(dp(22),dp(12),dp(22),dp(8));
  FrameLayout.LayoutParams kp=new FrameLayout.LayoutParams(-2,-2);
  kp.gravity=Gravity.TOP|Gravity.RIGHT;root.addView(clk,kp);
  d.setContentView(root,new ViewGroup.LayoutParams(-1,-1));
  // any key exits (consume down+up so nothing clicks through)
  d.setOnKeyListener((dlg,code,ev)->{
   if(ev.getAction()==KeyEvent.ACTION_DOWN)hideSaver(true);
   return true;});
  root.setOnTouchListener((v,ev)->{hideSaver(true);return true;});
  d.setOnDismissListener(x->{if(saverDialog==d)saverDialog=null;});
  try{d.show();}catch(Exception e){saverOn=false;saverDialog=null;return;}
  if(d.getWindow()!=null){
   d.getWindow().setLayout(-1,-1);
   d.getWindow().addFlags(WindowManager.LayoutParams.FLAG_FULLSCREEN
    |WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
   d.getWindow().setDimAmount(0f);
  }
  final List<Bitmap> frames=new ArrayList<>();
  final List<String> labels=new ArrayList<>();
  final int[] idx={0};
  final SimpleDateFormat hf=new SimpleDateFormat("HH:mm",
   new Locale("el","GR"));
  hf.setTimeZone(TimeZone.getTimeZone("Europe/Athens"));
  Runnable paint=()->{
   clk.setText(hf.format(new Date()));
   String np=saverNowPlaying();
   String lab=frames.isEmpty()?"φόρτωση δορυφορικής εικόνας…"
    :labels.get(Math.min(idx[0],labels.size()-1));
   cap.setText("🛰 Δορυφόρος — Ελλάδα και γύρω  ·  "+lab
    +"  ·  Πηγή: EUMETSAT / NASA"
    +(np.isEmpty()?"":"\n"+np)
    +"  ·  οποιοδήποτε πλήκτρο για έξοδο");
  };
  paint.run();
  saverAnim=new Runnable(){public void run(){
   if(!saverOn)return;
   if(frames.size()>1){
    idx[0]=(idx[0]+1)%frames.size();
    img.setImageBitmap(frames.get(idx[0]));
   }
   paint.run();
   saverHandler.postDelayed(this,
    frames.size()>1&&idx[0]==frames.size()-1?1600:900);
  }};
  saverHandler.postDelayed(saverAnim,900);
  // fetch last-hour frames now, then refresh every 10 min while
  // shown (satellite cadence) so clouds stay ~live for hours
  saverReload=new Runnable(){public void run(){
   if(!saverOn)return;
   new Thread(()->{
    long base=(System.currentTimeMillis()-20*60000L)/600000L*600000L;
    long[] times={0,base-10*60000L,base-20*60000L,base-30*60000L,
     base-40*60000L,base-50*60000L};
    List<Bitmap> nf=new ArrayList<>();List<String> nl=new ArrayList<>();
    SimpleDateFormat lf2=new SimpleDateFormat("HH:mm",new Locale("el","GR"));
    lf2.setTimeZone(TimeZone.getTimeZone("Europe/Athens"));
    for(int i=times.length-1;i>=0;i--){
     if(!saverOn)return;
     Bitmap b=satFetch(times[i]);if(b==null)continue;
     nf.add(b);
     nl.add(i==0?"τελευταία εικόνα (περίπου live)"
      :"εικόνα "+lf2.format(new Date(times[i]))+" ώρα Ελλάδας");
    }
    if(!saverOn||nf.isEmpty())return;
    runOnUiThread(()->{
     if(!saverOn)return;
     frames.clear();frames.addAll(nf);
     labels.clear();labels.addAll(nl);
     idx[0]=frames.size()-1;
     img.setImageBitmap(frames.get(idx[0]));
     paint.run();
    });
   }).start();
   saverHandler.postDelayed(this,10*60000L);
  }};
  saverReload.run();
 }
 void saverDialog(){
  int cur=saverMin();
  String[] names={(cur==0?"✓ ":"")+"Κλειστή (OFF)",
   (cur==5?"✓ ":"")+"Μετά από 5 λεπτά αδράνειας",
   (cur==90?"✓ ":"")+"Μετά από 90 λεπτά αδράνειας",
   (cur==180?"✓ ":"")+"Μετά από 180 λεπτά αδράνειας"};
  int[] vals={0,5,90,180};
  showList("🛰 Προφύλαξη δορυφόρου — ⚠ όσο φαίνεται, οι αγώνες κρύβονται",
   names,w->{
    sp.edit().putInt("satsaver_min",vals[w]).apply();
    pokeSaver();
    Toast.makeText(this,vals[w]==0
     ?"🛰 Προφύλαξη δορυφόρου: OFF"
     :"🛰 Προφύλαξη μετά από "+vals[w]
      +" λεπτά · ⚠ κρύβει τους αγώνες όσο φαίνεται"
      +" · οποιοδήποτε πλήκτρο την κλείνει"
      +" · ράδιο/Space/podcast συνεχίζουν",
     Toast.LENGTH_LONG).show();
   });
 }
 TextView wSpaces=null,wPodCard=null,libCardTitle=null; ImageView libCardImg=null;
 int cardTick=0; boolean cardRotOn=false; Handler cardHandler=new Handler(Looper.getMainLooper()); long spacesCardScanAt=0;
 // v5.1: theme presets. A preset sets background + accent +
 // dark/light together; background and accent can then be changed
 // separately. Everything is saved in SharedPreferences and
 // survives reinstall-over (same signature).
 String[] wallNames={"Μαλακό σκούρο για μάτια","Μπλε γυάλινο","Σκοτεινό μαύρο OLED","Θάλασσα Αιγαίου","Πράσινο","Μοβ ηλιοβασίλεμα","Κόκκινο κινηματογραφικό","Ανθρακί γραφίτης","Βαθύ μπλε νύχτας","Πετρόλ τιρκουάζ","Χρυσό μαύρο","Φωτεινό","🖼 Αιγαίο ηλιοβασίλεμα","🖼 Χίος θάλασσα","🖼 Βουνό νύχτα","🖼 Δάσος ομίχλη","🖼 Πόλη νύχτα","🖼 Στάδιο φώτα","🎄 Χριστούγεννα","🎄 Χριστούγεννα σκοτεινό","🎆 Πρωτοχρονιά 2027","🎆 Πρωτοχρονιά 2027 σκοτεινό","☘ Παναθηναϊκός","☘ Παναθηναϊκός σκοτεινό","🔴 Ολυμπιακός","🔴 Ολυμπιακός σκοτεινό","🟡 ΑΕΚ","🟡 ΑΕΚ σκοτεινό","⚫ ΠΑΟΚ","⚫ ΠΑΟΚ σκοτεινό","🟡 Άρης","🟡 Άρης σκοτεινό","🔵 Ηρακλής","🔵 Ηρακλής σκοτεινό","🖼 Ταπετσαρία από συσκευή"};
 int[][] wallCols={
  {0xFF0D1117,0xFF151B23,0xFF1D242E,0xFF10151C},
  {0xFF04125C,0xFF083AA8,0xFF087AA8,0xFF1C3C8C},
  {0xFF050505,0xFF101018,0xFF1B1B28,0xFF000000},
  {0xFF003B5C,0xFF0077A8,0xFF00A8B5,0xFF7ED6C8},
  {0xFF032B16,0xFF075C2E,0xFF0E8A4A,0xFF123B2A},
  {0xFF2B1055,0xFF6C1BD1,0xFFC94B8A,0xFFFF9A5A},
  {0xFF2B0505,0xFF6E0B0B,0xFFB3122E,0xFF2B2B35},
  {0xFF0B0D10,0xFF171B21,0xFF232A33,0xFF0E1116},
  {0xFF020617,0xFF0A1E4A,0xFF123A7A,0xFF06122E},
  {0xFF02252B,0xFF064E5A,0xFF0B7A7A,0xFF04333D},
  {0xFF120D02,0xFF2B1E05,0xFF4A3208,0xFF171106},
  {0xFF96CDFF,0xFFBEE6FF,0xFFE1F5FF,0xFFFFFFFF},
  {0xFF1B1035,0xFF7A2E5A,0xFFE86A4A,0xFF12263F},{0xFF041E33,0xFF075985,0xFF0E7490,0xFF164E63},
  {0xFF020617,0xFF0F2440,0xFF1E3A5F,0xFF0B1220},{0xFF04150E,0xFF0B2E1F,0xFF14532D,0xFF071A12},
  {0xFF050816,0xFF101A3A,0xFF1E2A5A,0xFF0A0F24},{0xFF03130A,0xFF064E2B,0xFF0B7A43,0xFF052E1B},
  {0xFF1A0E08,0xFF3A1E0E,0xFF6B3410,0xFF120A06},{0xFF03130A,0xFF064E2B,0xFF0B5A34,0xFF02100A},
  {0xFF0A1030,0xFF1E2A6B,0xFF8A6A1A,0xFF070B22},{0xFF050816,0xFF101A3A,0xFF3A4A8A,0xFF04060F},
  {0xFF032B16,0xFF075C2E,0xFF0E8A4A,0xFF02100A},{0xFF02100A,0xFF04331B,0xFF075C2E,0xFF010805},
  {0xFF2B0505,0xFF6E0B0B,0xFFB3122E,0xFF160303},{0xFF160303,0xFF3D0606,0xFF6E0B0B,0xFF0A0202},
  {0xFF120D02,0xFF2B1E05,0xFF8A6A1A,0xFF0A0701},{0xFF0A0701,0xFF1C1404,0xFF4A3208,0xFF050301},
  {0xFF0B0D10,0xFF232A33,0xFF4A5568,0xFF05070A},{0xFF05070A,0xFF141A21,0xFF2A3442,0xFF020304},
  {0xFF1A1002,0xFF4A3208,0xFFB57E10,0xFF0D0801},{0xFF0D0801,0xFF2B1E05,0xFF6B4A0A,0xFF060401},
  {0xFF020617,0xFF0A2A6B,0xFF1450B4,0xFF01040F},{0xFF01040F,0xFF061A42,0xFF0A2A6B,0xFF000208},{0xFF0D1117,0xFF151B23,0xFF1D242E,0xFF10151C}};
 String[] accentNames={"Μπλε ουρανού","Τιρκουάζ","Πράσινο","Χρυσό","Μοβ","Ροζ","Κόκκινο","Πορτοκαλί","Ασημί λευκό","Μαλακό γκρι-μπλε"};
 int[] accentCols={0xFF409CFF,0xFF2DD4BF,0xFF34D399,0xFFF5B041,0xFFA78BFA,0xFFF472B6,0xFFF87171,0xFFFB923C,0xFFE5E7EB,0xFF8FA6BC};
 int[] themeAccent={9,0,8,1,2,4,6,8,0,1,3,0,5,1,0,2,0,2,3,2,3,3,2,2,6,6,3,3,8,8,3,3,0,0,9};
 boolean softTheme(){return dark&&themeIdx()==0;}
 int wallIdx(){int i=sp.getInt("wallpaper",0);return i<0||i>=wallNames.length?0:i;}
 int themeIdx(){int i=sp.getInt("theme",wallIdx());return i<0||i>=wallNames.length?wallIdx():i;}
 int accentIdx(){int i=sp.getInt("accent",themeAccent[themeIdx()]);return i<0||i>=accentNames.length?0:i;}
 int accent(){return accentCols[accentIdx()];}
 int alpha(int c,int a){return Color.argb(a,Color.red(c),Color.green(c),Color.blue(c));}
 String[] marked(String[] names,int cur){String[] o=new String[names.length];for(int i=0;i<names.length;i++)o[i]=(i==cur?"✓ ":"")+names[i];return o;}
 // v7.57: short holiday sound only when a holiday theme is
 // selected/opened. Never continuous, never on home return,
 // and skipped while radio/Space/podcast already plays.
 void playHolidaySound(int i){
  if(i<18||i>21)return;
  if(!sp.getBoolean("holiday_sound",true))return;
  if(radioPlaying||(mmPlaying&&!mmPaused))return;
  try{
   int rid=getResources().getIdentifier(i<=19?"holiday_xmas":"holiday_newyear","raw",getPackageName());
   if(rid==0)return;
   android.media.MediaPlayer mp=android.media.MediaPlayer.create(this,rid);
   if(mp==null)return;
   mp.setVolume(0.35f,0.35f);
   mp.setOnCompletionListener(m->{try{m.release();}catch(Exception e){}});
   mp.setOnErrorListener((m,a,b)->{try{m.release();}catch(Exception e){}return true;});
   mp.start();
  }catch(Exception e){}
 }
 void applyTheme(int i){dark=i!=11;
  sp.edit().putInt("theme",i).putInt("wallpaper",i).putInt("accent",themeAccent[i]).putBoolean("dark",dark).apply();
  build();tickOnce();loadAll();Toast.makeText(this,"Θέμα: "+wallNames[i],Toast.LENGTH_SHORT).show();playHolidaySound(i);}
 void applyWallpaper(int i){dark=i!=11;
  sp.edit().putInt("wallpaper",i).putBoolean("dark",dark).apply();
  build();tickOnce();loadAll();Toast.makeText(this,"Φόντο: "+wallNames[i],Toast.LENGTH_SHORT).show();playHolidaySound(i);}
 void applyAccent(int i){sp.edit().putInt("accent",i).apply();
  build();tickOnce();loadAll();Toast.makeText(this,"Χρώμα έμφασης: "+accentNames[i],Toast.LENGTH_SHORT).show();}
 // v7.60 compact grouped theme/background choice (user rule:
 // category first, then item, then light/dark where it exists).
 boolean pendingWallTheme=true;
 java.io.File customWallFile(){return new java.io.File(getFilesDir(),"custom_wall.jpg");}
 boolean hasCustomWall(){java.io.File f=customWallFile();return f.exists()&&f.length()>0;}
 void applyWallChoice(boolean themeMode,int i){if(themeMode)applyTheme(i);else applyWallpaper(i);}
 void chooseLightDark(boolean themeMode,int base,String label){
  int cur=themeMode?themeIdx():wallIdx();
  String[] opts={(cur==base?"✓ ":"")+"☀ Ανοιχτό",(cur==base+1?"✓ ":"")+"🌙 Σκούρο"};
  showList(label+" — Ανοιχτό ή Σκούρο;",opts,w->applyWallChoice(themeMode,base+w));
 }
 void chooseWallGrouped(boolean themeMode){
  int cur=themeMode?themeIdx():wallIdx();
  String[] cats={
   (cur<=11?"✓ ":"")+"🎨 Μόνο χρώμα",
   (cur>=12&&cur<=17?"✓ ":"")+"🖼 Μόνο φωτογραφία",
   (cur>=18&&cur<=21?"✓ ":"")+"🎄 Εορταστικά",
   (cur>=22&&cur<=33?"✓ ":"")+"🏟 Ομάδες",
   (cur==34?"✓ ":"")+"📷 Ταπετσαρία από συσκευή"};
  showList(themeMode?"Θέμα (φόντο + έμφαση μαζί)":"Φόντο",cats,w->{
   if(w==0||w==1){
    int from=w==0?0:12,to=w==0?11:17;
    String[] names=new String[to-from+1];
    for(int i=from;i<=to;i++)names[i-from]=(i==cur?"✓ ":"")+wallNames[i];
    showList(w==0?"🎨 Μόνο χρώμα":"🖼 Μόνο φωτογραφία",names,
     ww->applyWallChoice(themeMode,from+ww));
   }else if(w==2){
    String[] names={(cur==18||cur==19?"✓ ":"")+"🎄 Χριστούγεννα",
     (cur==20||cur==21?"✓ ":"")+"🎆 Πρωτοχρονιά 2027"};
    showList("🎄 Εορταστικά",names,ww->chooseLightDark(themeMode,
     ww==0?18:20,ww==0?"🎄 Χριστούγεννα":"🎆 Πρωτοχρονιά 2027"));
   }else if(w==3){
    String[] tn={"☘ Παναθηναϊκός","🔴 Ολυμπιακός","🟡 ΑΕΚ","⚫ ΠΑΟΚ","🟡 Άρης","🔵 Ηρακλής"};
    String[] names=new String[tn.length];
    for(int i=0;i<tn.length;i++)names[i]=(cur==22+i*2||cur==23+i*2?"✓ ":"")+tn[i];
    showList("🏟 Ομάδες",names,ww->chooseLightDark(themeMode,22+ww*2,tn[ww]));
   }else{
    if(hasCustomWall()){
     showList("📷 Ταπετσαρία από συσκευή",new String[]{
      (cur==34?"✓ ":"")+"Χρήση ταπετσαρίας μου",
      "🔄 Αλλαγή εικόνας","🗑 Αφαίρεση ταπετσαρίας"},ww->{
      if(ww==0)applyWallChoice(themeMode,34);
      else if(ww==1)pickCustomWall(themeMode);
      else{
       try{customWallFile().delete();}catch(Exception e){}
       if(wallIdx()==34||themeIdx()==34)applyTheme(0);
       else{build();tickOnce();}
       Toast.makeText(this,"Η ταπετσαρία αφαιρέθηκε",Toast.LENGTH_SHORT).show();
      }});
    }else pickCustomWall(themeMode);
   }
  });
 }
 void pickCustomWall(boolean themeMode){
  pendingWallTheme=themeMode;
  try{
   Intent i=new Intent(Intent.ACTION_OPEN_DOCUMENT);
   i.addCategory(Intent.CATEGORY_OPENABLE);i.setType("image/*");
   startActivityForResult(i,81);
  }catch(Exception e){
   try{
    Intent i=new Intent(Intent.ACTION_GET_CONTENT);
    i.addCategory(Intent.CATEGORY_OPENABLE);i.setType("image/*");
    startActivityForResult(Intent.createChooser(i,"Επιλογή εικόνας"),81);
   }catch(Exception e2){
    Toast.makeText(this,"Δεν βρέθηκε εφαρμογή επιλογής εικόνας στη συσκευή",Toast.LENGTH_LONG).show();
   }
  }
 }
 void saveCustomWall(Uri uri){
  new Thread(()->{
   boolean ok=false;
   try{
    java.io.InputStream in=getContentResolver().openInputStream(uri);
    Bitmap bmp=BitmapFactory.decodeStream(in);if(in!=null)in.close();
    if(bmp!=null){
     int max=1920,w=bmp.getWidth(),h=bmp.getHeight();
     if(w>max||h>max){
      float sc=Math.min((float)max/w,(float)max/h);
      bmp=Bitmap.createScaledBitmap(bmp,Math.max(1,(int)(w*sc)),Math.max(1,(int)(h*sc)),true);
     }
     java.io.FileOutputStream out=new java.io.FileOutputStream(customWallFile());
     ok=bmp.compress(Bitmap.CompressFormat.JPEG,88,out);out.close();
    }
   }catch(Exception e){}
   final boolean fok=ok;
   runOnUiThread(()->{
    if(fok)applyWallChoice(pendingWallTheme,34);
    else Toast.makeText(this,"Δεν διαβάστηκε η εικόνα, δοκιμάστε άλλη",Toast.LENGTH_LONG).show();
   });
  }).start();
 }
 // v7.59: team theme only on explicit tap; news team and theme
 // stay independent otherwise.
 void applyTeamTheme(){
  String[] tn={"Παναθηναϊκός","Ολυμπιακός","ΑΕΚ","ΠΑΟΚ","Άρης","Ηρακλής"};
  int k=-1;for(int i=0;i<tn.length;i++)if(tn[i].equals(team()))k=i;
  if(k<0){Toast.makeText(this,team().equals("Όλες")?"Διαλέξτε πρώτα αγαπημένη ομάδα":"Για αυτή την ομάδα δεν υπάρχει θέμα ακόμα",Toast.LENGTH_LONG).show();return;}
  chooseLightDark(true,22+k*2,tn[k]);
 }
 String[] teamKeys(String t){
  if(t.equals("Παναθηναϊκός"))return new String[]{"παναθηναϊκ","παο ","παο.","παο:","τριφύλλι","πράσινοι","πράσινων"};
  if(t.equals("Ολυμπιακός"))return new String[]{"ολυμπιακ","οσφπ","ερυθρόλευκ","θρύλος","θρύλου"};
  if(t.equals("ΑΕΚ"))return new String[]{"αεκ","ένωση","ένωσης","κιτρινόμαυρ","δικέφαλος"};
  if(t.equals("ΠΑΟΚ"))return new String[]{"παοκ","δικέφαλος του βορρά","ασπρόμαυρ"};
  if(t.equals("Άρης"))return new String[]{"άρης","άρη ","άρη.","κιτρινόμαυρ"};
  if(t.equals("Ηρακλής"))return new String[]{"ηρακλής","ηρακλή","γηραιός","κυανόλευκ"};
  return new String[]{t.toLowerCase(new Locale("el"))};
 }
 boolean teamNewsHit(NewsItem n,String t){
  String all=(" "+n.title+" "+n.desc+" ").toLowerCase(new Locale("el"));
  for(String k:teamKeys(t))if(all.contains(k))return true;
  return false;
 }
 protected void onCreate(Bundle s){super.onCreate(s);sp=getSharedPreferences("gr",MODE_PRIVATE);dark=sp.getBoolean("dark",true);if(!sp.getBoolean("theme51",false)){if(sp.getInt("wallpaper",0)==6)sp.edit().putInt("wallpaper",10).putInt("theme",10).apply();sp.edit().putBoolean("theme51",true).apply();}
  if(!sp.getBoolean("theme52",false)){SharedPreferences.Editor e=sp.edit();if(sp.contains("wallpaper"))e.putInt("wallpaper",Math.min(11,sp.getInt("wallpaper",0)+1));if(sp.contains("theme"))e.putInt("theme",Math.min(11,sp.getInt("theme",0)+1));e.putBoolean("theme52",true).apply();}if(!sp.getBoolean("widgets53",false)){String cur=sp.getString("widgetorder",null);if(cur!=null){List<String> o=new ArrayList<>();for(String x:new String[]{"remind"})if(!cur.contains(x))o.add(x);for(String x:cur.split(","))if(!x.isEmpty()&&!o.contains(x))o.add(x);StringBuilder sb=new StringBuilder();for(String x:o){if(sb.length()>0)sb.append(",");sb.append(x);}sp.edit().putString("widgetorder",sb.toString()).apply();}sp.edit().putBoolean("widgets53",true).apply();}if(!sp.getBoolean("notvhub60",false)){String cur=sp.getString("widgetorder",null);if(cur!=null){List<String> o=new ArrayList<>();for(String x:cur.split(","))if(!x.isEmpty()&&!x.equals("tvhub")&&!o.contains(x))o.add(x);StringBuilder sb=new StringBuilder();for(String x:o){if(sb.length()>0)sb.append(",");sb.append(x);}sp.edit().putString("widgetorder",sb.toString()).apply();}sp.edit().remove("tvhub_url").remove("tvhub_title").remove("tvhub_pos").remove("tvhub_dur").remove("tvhub_history").putBoolean("notvhub60",true).apply();}if(!sp.getBoolean("noradio61",false)){String cur=sp.getString("widgetorder",null);if(cur!=null){List<String> o=new ArrayList<>();for(String x:cur.split(","))if(!x.isEmpty()&&!x.equals("radio")&&!o.contains(x))o.add(x);StringBuilder sb=new StringBuilder();for(String x:o){if(sb.length()>0)sb.append(",");sb.append(x);}sp.edit().putString("widgetorder",sb.toString()).apply();}sp.edit().remove("radio_last").putBoolean("noradio61",true).apply();}
  if(!sp.getBoolean("boubou_v752",false)){sp.edit().putBoolean("boubou_sound",false).putBoolean("boubou_v752",true).apply();}if(!sp.getBoolean("boubou_v756",false)){SharedPreferences.Editor e=sp.edit();if(sp.getString("boubou_name","").trim().isEmpty()&&!sp.getString("boubou_url","").isEmpty())e.putString("boubou_name","Μπουμπού");e.putBoolean("boubou_v756",true).apply();}if(!sp.getBoolean("home764",false)){sp.edit().putString("home_big",sp.getString("home_big","broadcasts")).putString("home_small",sp.getString("home_small","radio")).putBoolean("radio66",true).putBoolean("home764",true).apply();}fullBroadcasts=bcLastGood();if(!bcCacheable(fullBroadcasts))fullBroadcasts="Φόρτωση μεταδόσεων…";if(!sp.getBoolean("weatherAuto29",false))sp.edit().putBoolean("weatherAuto",true).putBoolean("weatherAuto29",true).apply();build();tick();loadAll();maybeChangelog();maybeUpdateCheck();startUpdateTimer();registerWakeReceiver();startBoubouWatch();if(boubouOn(sp))startGoalService(this,false);}
 boolean lastNotifAccess=false;boolean notifAccessInit=false;
 // v7.0: radio is a home-screen player - opening any app (or
 // leaving home) stops it automatically. Internal dialogs do
 // not pause the activity, so menus/panels keep it playing.
 protected void onPause(){super.onPause();homeForeground=false;updRemindPending=true;
  // v7.46: leaving home -> overlay pill takes over in other apps
  if(((sp.getBoolean("goalalerts",false)||pillWanted(sp))&&canOverlay(this))||boubouOn(sp))startGoalService(this,false);
  saverResumed=false;
  if(saverRun!=null)saverHandler.removeCallbacks(saverRun);
  if(saverOn)hideSaver(false); // audio untouched, keeps playing
  // v7.12 (user): returning to home must NOT stop radio/Spaces/
  // podcast - they keep playing until stopped by the user or
  // another app is opened (launchPkg/openUrl/openLibraryItem).
 }
 protected void onDestroy(){updHandler.removeCallbacks(updTimerRun);if(wakeReceiver!=null){try{unregisterReceiver(wakeReceiver);}catch(Exception e){}wakeReceiver=null;}super.onDestroy();}
 protected void onResume(){super.onResume();homeForeground=true;saverResumed=true;maybeUpdateCheck();pokeSaver();appsCache=null;if(dockView!=null)renderDock(0);
  if(widgetRow!=null)renderWidgets(null,false);if(clock!=null)tickOnce();startCardRotation();
  boolean na=notifAccessEnabled();
  if(notifAccessInit&&na!=lastNotifAccess){Toast.makeText(this,na?"Email ειδοποιήσεις ενεργές ✓":"Email ειδοποιήσεις ανενεργές",Toast.LENGTH_LONG).show();loadAll();}
  lastNotifAccess=na;notifAccessInit=true;
  if(((sp.getBoolean("goalalerts",false)||pillWanted(sp))&&canOverlay(this))||boubouOn(sp))startGoalService(this,false);
  new Handler(Looper.getMainLooper()).postDelayed(()->maybeBoubouDialog(),1500);
  if(sp.getBoolean("clockoverlay",true)&&!canOverlay(this)&&!sp.getBoolean("clockprompt65",false)){
   sp.edit().putBoolean("clockprompt65",true).apply();
   new Handler(Looper.getMainLooper()).postDelayed(()->{
    if(isFinishing())return;
    showList("🕐 Ρολόι πάνω μέση (+ VPN)",new String[]{
     "Δώστε άδεια εμφάνισης πάνω από εφαρμογές",
     "Όχι τώρα",
     "Κλείστε το ρολόι πάνω μέση (OFF)"},w->{
     if(w==0){
      Toast.makeText(this,"Ενεργοποιήστε τον Ελληνικό TV Launcher και γυρίστε πίσω με Back",Toast.LENGTH_LONG).show();
      try{Intent i=new Intent(android.provider.Settings.ACTION_MANAGE_OVERLAY_PERMISSION,
        Uri.parse("package:"+getPackageName()));startActivity(i);}catch(Exception e){
       try{startActivity(new Intent(android.provider.Settings.ACTION_MANAGE_OVERLAY_PERMISSION));}catch(Exception e2){}}
     }else if(w==2){
      sp.edit().putBoolean("clockoverlay",false).apply();tickOnce();
      Toast.makeText(this,"🕐 Ρολόι: OFF",Toast.LENGTH_SHORT).show();
     }
    });
   },900);
  }}

 GradientDrawable grad(int[] cols,float r){GradientDrawable g=new GradientDrawable(GradientDrawable.Orientation.TL_BR,cols);g.setCornerRadius(r);return g;}
 GradientDrawable glass(boolean focus){int w1=wallCols[wallIdx()][1],w0=wallCols[wallIdx()][0];
  // v7.65: focus = clear stroke only. Filling the whole big
  // panel with accent made it bright green in the device photo
  // and hurt readability/eyes.
  GradientDrawable g=dark?grad(new int[]{alpha(darken(w1,focus?30:42),focus?178:152),alpha(darken(w0,focus?10:18),focus?168:136)},32):grad(new int[]{Color.argb(focus?222:205,248,252,255),Color.argb(focus?210:190,235,244,255)},32);
  g.setStroke(focus?4:1,focus?alpha(lighten(accent(),softTheme()?25:70),softTheme()?190:245):Color.argb(dark?72:90,255,255,255));return g;}
 GradientDrawable panelGlass(){int w1=wallCols[wallIdx()][1],w0=wallCols[wallIdx()][0];
  GradientDrawable g=dark?grad(new int[]{alpha(darken(w1,58),244),alpha(darken(w0,8),240),alpha(darken(w1,72),244)},38):grad(new int[]{Color.argb(246,255,255,255),Color.argb(240,238,246,255)},38);
  g.setStroke(1,dark?alpha(lighten(accent(),40),120):Color.argb(120,120,160,210));return g;}
 // v7.67: full-screen addon background - square corners and
 // fully opaque, so home addon/dock/now-playing bars can never
 // show through or overlap the opened addon.
 GradientDrawable panelGlassFull(){int w1=wallCols[wallIdx()][1],w0=wallCols[wallIdx()][0];
  return dark?grad(new int[]{alpha(darken(w1,58),255),alpha(darken(w0,8),255),alpha(darken(w1,72),255)},0)
   :grad(new int[]{Color.argb(255,255,255,255),Color.argb(255,238,246,255)},0);}
 int panelFg(){return softTheme()?Color.rgb(219,228,238):dark?Color.WHITE:Color.rgb(10,34,72);}
 int panelMuted(){return dark?Color.argb(190,214,230,248):Color.rgb(74,98,128);}
 int fg(){return softTheme()?Color.rgb(219,228,238):dark?Color.WHITE:Color.rgb(8,32,72);}
 void focusFx(final View v,final Runnable bgReset){focusFx(v,bgReset,1.065f);}
 void focusFx(final View v,final Runnable bgReset,final float sc){
  v.setFocusable(true);v.setFocusableInTouchMode(false);
  v.setOnFocusChangeListener((view,f)->{
   view.animate().scaleX(f?sc:1f).scaleY(f?sc:1f).setDuration(230).setInterpolator(new OvershootInterpolator(1.4f)).start();
   if(bgReset!=null)bgReset.run();
  });
 }
 TextView tv(String t,float sz,boolean b,int color){TextView x=new TextView(this);x.setText(t);x.setTextSize(sz);x.setTextColor(color);if(b)x.setTypeface(Typeface.create("sans-serif-medium",Typeface.BOLD));x.setIncludeFontPadding(true);x.setLineSpacing(2f,1.14f);return x;}
 LinearLayout row(){LinearLayout l=new LinearLayout(this);l.setOrientation(LinearLayout.HORIZONTAL);l.setGravity(Gravity.CENTER_VERTICAL);return l;}
 void enter(View v,int delay){v.setVisibility(View.VISIBLE);v.setAlpha(1f);v.setTranslationY(0f);}
 int dp(float v){return Math.round(v*getResources().getDisplayMetrics().density);}

 // v7.64 home addons
 String bigAddon(){return sp.getString("home_big","broadcasts");}
 String smallAddon(){return sp.getString("home_small","radio");}
 String addonName(String id){
  if(id.equals("broadcasts"))return "📺 Μεταδόσεις";
  if(id.equals("weather"))return "☁ Καιρός";
  if(id.equals("news"))return "≡ Ειδήσεις";
  if(id.equals("radio"))return "📻 Ράδιο";
  if(id.equals("tvguide"))return "📺 Πρόγραμμα TV";
  if(id.equals("nameday"))return "🎂 Εορτολόγιο";
  if(id.equals("spaces"))return "🇬🇷 Ελληνικά Spaces";
  return id;
 }
 String addonBody(String id){
  try{
   if(id.equals("broadcasts"))return firstLines(fullBroadcasts,8);
   if(id.equals("weather"))return weatherCardBody();
   if(id.equals("news"))return newsCardBody(newsList,fullNews);
   if(id.equals("radio"))return (radioName!=null?radioName.getText().toString():"Ράδιο")+"\n"+(radioNow!=null?radioNow.getText().toString():"");
   if(id.equals("tvguide"))return tgCardBody();
   if(id.equals("nameday"))return namedayBody();
   if(id.equals("spaces"))return spacesWidgetBody();
  }catch(Exception e){}
  return "";
 }
 void openAddon(String id){
  if(id.equals("broadcasts"))showBroadcasts();
  else if(id.equals("weather"))showText("Καιρός",fullWeather);
  else if(id.equals("news"))showNews("Ειδήσεις",newsList,fullNews);
  else if(id.equals("radio"))showStationList();
  else if(id.equals("tvguide"))showTvGuide();
  else if(id.equals("nameday"))showText("Εορτολόγιο",namedayDetail());
  else if(id.equals("spaces"))showSpacesPanel();
 }
 void chooseHomeAddon(boolean big){
  String[] ids={"broadcasts","weather","news","radio","tvguide","nameday","spaces"};
  String[] names=new String[ids.length];
  String cur=big?bigAddon():smallAddon();
  for(int i=0;i<ids.length;i++)names[i]=addonName(ids[i])+(ids[i].equals(cur)?" ✓":"");
  showList(big?"Μεγάλο παράθυρο αριστερά":"Μικρό παράθυρο δεξιά",names,w->{
   sp.edit().putString(big?"home_big":"home_small",ids[w])
     .putBoolean("radio66",true).apply();
   build();tickOnce();loadAll();
  });
 }
 LinearLayout genericAddonPanel(String id,boolean big){
  LinearLayout panel=new LinearLayout(this);panel.setOrientation(LinearLayout.VERTICAL);
  panel.setPadding(dp(16),dp(12),dp(16),dp(12));panel.setBackground(glass(false));
  TextView t=tv(addonName(id).toUpperCase(new Locale("el")),big?16:14,true,dark?Color.argb(225,235,244,255):fg());
  t.setLetterSpacing(0.1f);panel.addView(t);
  View rule=new View(this);rule.setBackgroundColor(dark?Color.argb(52,255,255,255):Color.argb(55,20,60,110));
  LinearLayout.LayoutParams rp=new LinearLayout.LayoutParams(-1,1);rp.setMargins(0,dp(8),0,dp(8));panel.addView(rule,rp);
  TextView b=tv("",big?17:15,false,dark?Color.argb(242,248,251,255):fg());
  b.setText(bcColored(addonBody(id)));b.setMaxLines(big?10:5);
  b.setEllipsize(TextUtils.TruncateAt.END);panel.addView(b);
  panel.setTag((big?"homebig:":"homesmall:")+id);
  panel.setOnClickListener(v->openAddon(id));
  focusFx(panel,()->panel.setBackground(glass(panel.isFocused())),1.01f);
  return panel;
 }

 void build(){
  FrameLayout root=new FrameLayout(this);
  if(wallIdx()==34&&hasCustomWall()){try{android.graphics.drawable.BitmapDrawable bd=new android.graphics.drawable.BitmapDrawable(getResources(),android.graphics.BitmapFactory.decodeFile(customWallFile().getAbsolutePath()));bd.setGravity(Gravity.FILL);root.setBackground(bd);}catch(Exception e){root.setBackground(grad(wallCols[0],0));}}
  else if(wallIdx()>=12&&wallIdx()<=33){try{int rid=getResources().getIdentifier("wall"+(wallIdx()-11),"drawable",getPackageName());android.graphics.drawable.BitmapDrawable bd=new android.graphics.drawable.BitmapDrawable(getResources(),android.graphics.BitmapFactory.decodeResource(getResources(),rid));bd.setGravity(Gravity.FILL);root.setBackground(bd);}catch(Exception e){root.setBackground(grad(wallCols[wallIdx()],0));}}else root.setBackground(grad(wallCols[wallIdx()],0));
  if(wallIdx()>=12){View veil=new View(this);veil.setBackgroundColor(Color.argb(wallIdx()==34?72:(wallIdx()>=18?(wallIdx()%2==0?92:54):72),0,0,0));root.addView(veil,new FrameLayout.LayoutParams(-1,-1));}
  View orb=new View(this);orb.setBackground(grad(new int[]{alpha(accent(),softTheme()?18:72),alpha(accent(),0)},600));
  FrameLayout.LayoutParams op=new FrameLayout.LayoutParams(dp(420),dp(420));op.gravity=Gravity.TOP|Gravity.RIGHT;op.setMargins(0,-dp(180),-dp(120),0);root.addView(orb,op);

  // v7.73 Top bar (user 24/12 correction): gear back at the
  // RIGHT edge as before, NOT left; the big clock moved further
  // LEFT instead (clock block right margin 92dp below). Date/
  // version left, width-capped so the date can never run under
  // the centre status pill (pill half-width ~130 + edge/gaps).
  int swTopDp=getResources().getDisplayMetrics().widthPixels/Math.max(1,dp(1));
  topLine=tv("",15,true,dark?Color.WHITE:fg());topLine.setGravity(Gravity.LEFT);
  topLine.setSingleLine(true);topLine.setEllipsize(TextUtils.TruncateAt.END);
  topLine.setMaxWidth(dp(Math.max(110,swTopDp/2-180)));
  LinearLayout topRow=row();topRow.setGravity(Gravity.CENTER_VERTICAL);
  topRow.addView(topLine);
  TextView ver=tv("v7.75",12,true,dark?alpha(lighten(accent(),62),225):fg());
  LinearLayout.LayoutParams vp=new LinearLayout.LayoutParams(-2,-2);vp.setMargins(dp(12),0,0,0);topRow.addView(ver,vp);
  View tsp=new View(this);topRow.addView(tsp,new LinearLayout.LayoutParams(0,-2,1));
  Button gear=new Button(this);gear.setText("⚙");gear.setContentDescription("Ρυθμίσεις");gear.setTextSize(22);gear.setAllCaps(false);gear.setTextColor(Color.WHITE);
  gear.setBackground(glass(false));gear.setPadding(dp(10),0,dp(10),0);gear.setIncludeFontPadding(true);gear.setMinWidth(0);gear.setMinimumWidth(0);gear.setMinHeight(0);gear.setMinimumHeight(0);
  gear.setTag("gear");gear.setFocusable(true);gear.setFocusableInTouchMode(false);
  gear.setOnClickListener(v->settingsDialog());focusFx(gear,()->gear.setBackground(glass(gear.isFocused())),1.08f);
  topRow.addView(gear,new LinearLayout.LayoutParams(dp(52),dp(46))); // v7.73 gear right edge, as before
  FrameLayout.LayoutParams trp=new FrameLayout.LayoutParams(-1,dp(50));trp.gravity=Gravity.TOP|Gravity.LEFT|Gravity.RIGHT;trp.setMargins(dp(24),dp(12),dp(24),0);
  root.addView(topRow,trp);
  // v6.5: small digital clock TOP-CENTER on the home screen itself,
  // with discreet VPN beside it only while VPN is active. This is
  // in-activity, so it shows even before the overlay permission
  // (needed only inside other apps) is granted. Not focusable.
  buildTopBar(root);

  // v7.53: big clock + weather anchored top-RIGHT (user layout
  // swap 23/12). v7.73: clock moved further LEFT - right margin
  // 92dp = 24 edge + 52 gear + 16 gap, so weather/clock/seconds
  // end 16dp clear of the gear at the right edge, no overlap.
  int hDp=getResources().getDisplayMetrics().heightPixels/Math.max(1,dp(1));
  clock=tv("--:--",hDp<420?32:40,false,softTheme()?Color.rgb(196,208,222):dark?lighten(accent(),105):Color.rgb(8,70,160));
  clock.setTypeface(Typeface.create("sans-serif-light",Typeface.NORMAL));clock.setSingleLine(true);
  clockSec=tv("--",20,false,dark?alpha(lighten(accent(),48),225):Color.rgb(30,110,205));clockSec.setSingleLine(true);
  clockWeather=tv(sp.getString("clockweather","☁ --°"),19,false,softTheme()?Color.rgb(196,208,222):dark?lighten(accent(),105):Color.rgb(8,70,160));
  clockWeather.setSingleLine(true);
  LinearLayout clockRow=row();clockRow.setGravity(Gravity.RIGHT|Gravity.BOTTOM);
  LinearLayout.LayoutParams cwp=new LinearLayout.LayoutParams(-2,-2);cwp.setMargins(0,0,dp(18),dp(14));clockRow.addView(clockWeather,cwp);
  clockRow.addView(clock);
  LinearLayout.LayoutParams secp=new LinearLayout.LayoutParams(-2,-2);secp.setMargins(dp(6),0,0,dp(12));clockRow.addView(clockSec,secp);
  LinearLayout clockBlock=new LinearLayout(this);clockBlock.setOrientation(LinearLayout.VERTICAL);clockBlock.setGravity(Gravity.RIGHT);
  clockBlock.addView(clockRow);
  FrameLayout.LayoutParams cbp=new FrameLayout.LayoutParams(-2,-2);cbp.gravity=Gravity.TOP|Gravity.RIGHT;cbp.setMargins(0,dp(44),dp(92),0); // v7.73 clock left of gear, 16dp gap
  root.addView(clockBlock,cbp);

  // v7.53: upcoming sports broadcasts panel on the LEFT side
  // (where the big clock was); clock+radio right. OK = full list.
  LinearLayout bcPanel=new LinearLayout(this);bcPanel.setOrientation(LinearLayout.VERTICAL);
  bcPanel.setPadding(dp(14),dp(11),dp(14),dp(11));bcPanel.setBackground(glass(false));
  LinearLayout bcHead=row();
  TextView bcBadge=tv("📺",17,true,Color.WHITE);bcBadge.setGravity(Gravity.CENTER);
  GradientDrawable bcBg=grad(new int[]{lighten(accent(),24),accent(),darken(accent(),48)},18);
  bcBg.setStroke(1,Color.argb(110,255,255,255));bcBadge.setBackground(bcBg);
  bcHead.addView(bcBadge,new LinearLayout.LayoutParams(dp(36),dp(36)));
  TextView bcTitle=tv("ΕΠΟΜΕΝΕΣ ΜΕΤΑΔΟΣΕΙΣ",14,true,dark?Color.argb(225,235,244,255):fg());
  bcTitle.setLetterSpacing(0.14f);
  LinearLayout.LayoutParams btp=new LinearLayout.LayoutParams(0,-2,1);btp.setMargins(dp(9),0,0,0);bcHead.addView(bcTitle,btp);
  TextView bcChev=tv("›",24,false,dark?Color.argb(150,220,235,255):fg());bcHead.addView(bcChev);
  bcPanel.addView(bcHead);
  View bcRule=new View(this);bcRule.setBackgroundColor(dark?Color.argb(52,255,255,255):Color.argb(55,20,60,110));
  LinearLayout.LayoutParams brp=new LinearLayout.LayoutParams(-1,1);brp.setMargins(0,dp(8),0,dp(7));bcPanel.addView(bcRule,brp);
  // v7.20 (user): each match on ONE line - very small TV icon
  // for live (no red dot / LIVE word), TEAMS first and FIXED,
  // the rest (minute/score/channel, or time/channel) in the
  // remaining space, marquee-scrolling only if it does not fit.
  bcLines=new LinearLayout(this);bcLines.setOrientation(LinearLayout.VERTICAL);
  for(int i=0;i<bcRowViews.length;i++){
   LinearLayout brow=row();brow.setGravity(Gravity.CENTER_VERTICAL);
   // v7.61: channel logo first (name badge fallback), then
   // time/live, then teams marquee.
   // v7.71: badge shows ONLY the channel in full on one
   // adaptive line (Magenta Sport 1, Novasports 1) - no
   // provider logo/name on top, never cut (user 24/12).
   LinearLayout logoWrap2=new LinearLayout(this);logoWrap2.setOrientation(LinearLayout.VERTICAL);
   logoWrap2.setGravity(Gravity.CENTER);logoWrap2.setPadding(dp(4),dp(2),dp(4),dp(2));
   GradientDrawable chBg=new GradientDrawable();chBg.setColor(Color.argb(225,24,32,44));chBg.setCornerRadius(dp(8));
   chBg.setStroke(1,Color.argb(90,255,255,255));
   logoWrap2.setBackground(chBg);
   TextView bch=tv("",11f,true,Color.rgb(232,238,245));bch.setGravity(Gravity.CENTER);
   bch.setSingleLine(true);bch.setEllipsize(null);
   logoWrap2.addView(bch,new LinearLayout.LayoutParams(-1,-1));
   LinearLayout.LayoutParams blp=new LinearLayout.LayoutParams(dp(124),dp(38));
   blp.setMargins(0,0,dp(7),0);brow.addView(logoWrap2,blp);
   TextView bic=tv("",12.5f,true,dark?Color.argb(235,226,232,240):fg());bic.setGravity(Gravity.CENTER);
   bic.setSingleLine(true);bic.setEllipsize(TextUtils.TruncateAt.END);
   brow.addView(bic,new LinearLayout.LayoutParams(dp(74),dp(28)));
   TextView bt=tv("",15f,true,dark?Color.argb(242,248,251,255):fg());
   bt.setGravity(Gravity.CENTER_VERTICAL);bt.setSingleLine(true);
   bt.setEllipsize(TextUtils.TruncateAt.END);bt.setSelected(false); // v7.66 static, auto-shrink in updateBcPanel, never scrolls
   brow.addView(bt,new LinearLayout.LayoutParams(0,dp(28),1));
   TextView br=tv("",13,false,dark?Color.argb(205,220,235,255):fg());
   br.setVisibility(View.GONE);brow.addView(br,new LinearLayout.LayoutParams(0,dp(22)));
   bcIconViews[i]=bic;bcTeamViews[i]=bt;bcRestViews[i]=br;bcChanViews[i]=bch;bcBadgeViews[i]=logoWrap2;bcRowViews[i]=brow;
   bcLines.addView(brow,new LinearLayout.LayoutParams(-1,dp(40)));
  }
  bcPanel.addView(bcLines);
  updateBcPanel();
  bcPanel.setTag("broadcasts");
  bcPanel.setOnClickListener(v->showBroadcasts());
  focusFx(bcPanel,()->bcPanel.setBackground(glass(bcPanel.isFocused())),1.01f);
  // v7.64 measured layout (dp, 960x540 ref): top64 + bigH
  // ends 16dp above addon bar; big ends >=40dp before small.
  int swDp0=getResources().getDisplayMetrics().widthPixels/Math.max(1,dp(1));
  int addonTopDp=hDp-104-72; // v7.66 addon bar 72dp, bottom margin 104 = dock(76+20)+8 gap
  int bigTopDp=64,bigHDp=Math.max(190,addonTopDp-16-bigTopDp);
  int smallWDp=Math.min(340,Math.max(300,swDp0/3));
  int bigWDp=Math.max(420,Math.min(560,swDp0-24-smallWDp-64));
  FrameLayout.LayoutParams bcp=new FrameLayout.LayoutParams(dp(bigWDp),dp(bigHDp));
  bcp.gravity=Gravity.TOP|Gravity.LEFT;bcp.setMargins(dp(24),dp(bigTopDp),0,0);
  if(bigAddon().equals("broadcasts"))root.addView(bcPanel,bcp);
  else root.addView(genericAddonPanel(bigAddon(),true),bcp);

  // v6.7 LIBRARY lives as a widget in the news/weather bar
  // (renderWidgets); clicking it expands an info panel.
  // v7.53 RADIO: small player UNDER THE BIG CLOCK (right), logo+name,
  // now-playing line, favourites heart, scroll prev/next,
  // play/stop. Settings ON/OFF, default OFF.
  if(sp.getBoolean("radio66",false)){
   // v6.9: vertical panel - logo+FULL station name on top (wraps,
   // never cut by the buttons), controls in a row BELOW.
   radioPanel=new LinearLayout(this);radioPanel.setOrientation(LinearLayout.VERTICAL);
   radioPanel.setPadding(dp(12),dp(8),dp(12),dp(8));radioPanel.setBackground(glass(false));
   LinearLayout radioTop=row();
   FrameLayout logoWrap=new FrameLayout(this);
   radioInitials=tv("📻",17,true,Color.argb(235,220,235,255));radioInitials.setGravity(Gravity.CENTER);
   GradientDrawable rlg=new GradientDrawable();rlg.setColor(Color.argb(190,24,36,56));rlg.setCornerRadius(dp(10));
   radioInitials.setBackground(rlg);
   logoWrap.addView(radioInitials,new FrameLayout.LayoutParams(-1,-1));
   radioLogo=new ImageView(this);radioLogo.setScaleType(ImageView.ScaleType.CENTER_CROP);
   radioLogo.setClipToOutline(true);
   radioLogo.setOutlineProvider(new ViewOutlineProvider(){
    public void getOutline(View v,android.graphics.Outline o){
     o.setRoundRect(0,0,v.getWidth(),v.getHeight(),dp(10));}});
   logoWrap.addView(radioLogo,new FrameLayout.LayoutParams(-1,-1));
   radioTop.addView(logoWrap,new LinearLayout.LayoutParams(dp(46),dp(46)));
   LinearLayout rtxt=new LinearLayout(this);rtxt.setOrientation(LinearLayout.VERTICAL);
   TextView rlab=tv("📻 ΡΑΔΙΟ",10,true,dark?Color.argb(200,220,235,255):fg());rlab.setLetterSpacing(0.14f);
   rtxt.addView(rlab);
   radioName=tv("Φόρτωση σταθμών…",15,true,dark?Color.argb(245,248,251,255):fg());
   radioName.setSingleLine(true);radioName.setMaxLines(1);makeMarquee(radioName);
   rtxt.addView(radioName);
   // v7.7: song title BOLD + LARGER + gentle pulse (user 16/12).
   // 2 lines always reserved so the panel never jumps when a
   // title appears/changes; long titles wrap then ellipsize.
   // v7.8: title blink alternates WHITE <-> BLACK (user 16/12).
   // v7.9: pill fits the TITLE LENGTH only (wrap_content, not the
   // full panel width - user disliked the wide light frame), with
   // a DARKER shade + light stroke/shadow so letters stay distinct
   // in both white and black phases; letters bigger (18sp, user
   // could not see them well). Long titles wrap to 2 lines and the
   // pill grows with them; 2 lines reserved, no panel jump.
   // v7.10: shorter pill, title centred vertically, 20sp single
   // line; long titles marquee-scroll instead of shrinking/cutting
   radioNow=tv("",15,true,Color.WHITE);
   radioNow.setSingleLine(false);radioNow.setMinLines(1);radioNow.setMaxLines(2);
   radioNow.setEllipsize(TextUtils.TruncateAt.END);radioNow.setSelected(false); // v7.66 whole title, 2 lines, no marquee cut
   radioNow.setGravity(Gravity.CENTER_VERTICAL);
   radioNow.setIncludeFontPadding(false);
   radioNow.setPadding(dp(12),dp(3),dp(12),dp(3));
   radioNow.setShadowLayer(4f,0f,0f,Color.argb(210,235,245,255));
   rtxt.addView(radioNow,new LinearLayout.LayoutParams(-1,-2));
   // v7.6: diagnostics on their OWN tiny line - they must never
   // replace the now-playing song title (user priority 16/12).
   radioDiagView=tv("",10,false,dark?Color.argb(180,170,200,230):fg());
   radioDiagView.setSingleLine(true);radioDiagView.setEllipsize(TextUtils.TruncateAt.END);
   radioDiagView.setVisibility(View.GONE);
   rtxt.addView(radioDiagView);
   LinearLayout.LayoutParams rtp=new LinearLayout.LayoutParams(0,-2,1);rtp.setMargins(dp(10),0,dp(8),0);
   radioTop.addView(rtxt,rtp);
   radioPanel.addView(radioTop);
   Button rPrev=radioBtn("◀","radio:prev",v->stepStation(-1));
   radioFavBtn=radioBtn("♡","radio:fav",v->toggleFav());
   radioPlayBtn=radioBtn(radioPlaying?"⏹":"▶","radio:play",v->toggleRadio());
   Button rNext=radioBtn("▶|","radio:next",v->stepStation(1));
   Button rList=radioBtn("☰ Όλες οι επιλογές","radio:list",v->showStationList());rList.setTextSize(14);
   radioSleepBtn=radioBtn(sleepLabel(),"radio:sleep",v->showSleepMenu());
   radioSleepBtn.setTextSize(13);
   LinearLayout radioCtl=row();radioCtl.setGravity(Gravity.CENTER);
   LinearLayout.LayoutParams ctlp=new LinearLayout.LayoutParams(-1,-2);ctlp.setMargins(0,dp(6),0,0);
   radioPanel.addView(radioCtl,ctlp);
   radioCtl.addView(rPrev,new LinearLayout.LayoutParams(dp(44),dp(42)));
   LinearLayout.LayoutParams rfp=new LinearLayout.LayoutParams(dp(44),dp(42));rfp.setMargins(dp(6),0,0,0);
   radioCtl.addView(radioFavBtn,rfp);
   LinearLayout.LayoutParams rpp=new LinearLayout.LayoutParams(dp(54),dp(42));rpp.setMargins(dp(6),0,dp(6),0);
   radioCtl.addView(radioPlayBtn,rpp);
   radioCtl.addView(rNext,new LinearLayout.LayoutParams(dp(44),dp(42)));
   LinearLayout.LayoutParams rlp=new LinearLayout.LayoutParams(0,dp(42),1);rlp.setMargins(dp(6),0,0,0);
   radioCtl.addView(rList,rlp);
   LinearLayout.LayoutParams rsp=new LinearLayout.LayoutParams(dp(54),dp(42));rsp.setMargins(dp(6),0,0,0);
   radioCtl.addView(radioSleepBtn,rsp);
   // v7.65 small radio: station + now + play/stop + a VISIBLE
   // «Όλες οι επιλογές» button (user could not find how it
   // expands). OK on that button opens the big radio.
   rPrev.setVisibility(View.GONE);radioFavBtn.setVisibility(View.GONE);
   rNext.setVisibility(View.GONE);
   radioSleepBtn.setVisibility(View.GONE);
   radioPanel.setTag("homesmall:radio");
   radioPanel.setOnClickListener(v->showStationList());
   radioPanel.setFocusable(false);radioPanel.setFocusableInTouchMode(false);
   // v7.53: radio sits right under the big clock, same 440dp
   // width as the broadcasts panel opposite, capped to screen
   int swDp=getResources().getDisplayMetrics().widthPixels/Math.max(1,dp(1));
   int radioW=dp(Math.min(340,Math.max(300,swDp/3)));
   if(radioNow!=null)radioNow.setMaxWidth(Math.max(dp(200),radioW-dp(88)));
   FrameLayout.LayoutParams rdp=new FrameLayout.LayoutParams(radioW,dp(150));
   rdp.gravity=Gravity.TOP|Gravity.RIGHT;rdp.setMargins(0,dp(118),dp(24),0);
   if(smallAddon().equals("radio"))root.addView(radioPanel,rdp);
   else root.addView(genericAddonPanel(smallAddon(),false),rdp);
   // v7.53: explicit remote paths in the swapped layout -
   // broadcasts (left) <-> radio controls (right), gear -> radio
   bcPanel.setId(View.generateViewId());rPrev.setId(View.generateViewId());
   radioPlayBtn.setId(View.generateViewId());gear.setId(View.generateViewId());
   bcPanel.setNextFocusRightId(radioPlayBtn.getId());
   radioPlayBtn.setNextFocusLeftId(bcPanel.getId());
   gear.setNextFocusDownId(radioPlayBtn.getId()); // v7.73 gear right edge: down -> radio/small below it
   radioPlayBtn.setNextFocusUpId(gear.getId()); // radio up -> settings kept
  }else{radioPanel=null;
   int swDp2=getResources().getDisplayMetrics().widthPixels/Math.max(1,dp(1));
   FrameLayout.LayoutParams rdp2=new FrameLayout.LayoutParams(dp(Math.min(340,Math.max(300,swDp2/3))),dp(150));
   rdp2.gravity=Gravity.TOP|Gravity.RIGHT;rdp2.setMargins(0,dp(118),dp(24),0);
   root.addView(genericAddonPanel(smallAddon(),false),rdp2);}

  // Widgets anchored above dock
  widgetScroll=new HorizontalScrollView(this);widgetScroll.setHorizontalScrollBarEnabled(false);widgetScroll.setClipToPadding(false);widgetScroll.setClipChildren(false);
  widgetRow=row();widgetRow.setPadding(dp(6),dp(6),dp(6),dp(6));widgetRow.setClipChildren(false);widgetRow.setClipToPadding(false);widgetScroll.addView(widgetRow);
  renderWidgets(null,false);
  widgetScroll.post(()->widgetScroll.scrollTo(0,0));
  FrameLayout.LayoutParams hp=new FrameLayout.LayoutParams(-1,dp(72));hp.gravity=Gravity.BOTTOM;hp.setMargins(dp(18),0,dp(18),dp(104)); // v7.66 exactly above MiBox dock, 8dp gap
  root.addView(widgetScroll,hp);

  // Dock anchored to bottom
  dockScroll=new HorizontalScrollView(this);dockScroll.setHorizontalScrollBarEnabled(false);dockScroll.setClipToPadding(false);dockScroll.setClipChildren(false);
  dockView=row();dockView.setPadding(dp(10),dp(8),dp(10),dp(8));dockView.setClipChildren(false);dockView.setClipToPadding(false);dockView.setBackground(glass(false));
  dockScroll.addView(dockView);
  renderDock(-1);
  FrameLayout.LayoutParams dsp=new FrameLayout.LayoutParams(-1,dp(76));dsp.gravity=Gravity.BOTTOM;dsp.setMargins(dp(18),0,dp(18),dp(20));
  root.addView(dockScroll,dsp);

  TextView lic=tv("v7.75 · ◀ ▶ μέσα στη σειρά · ▲ ▼ αλλαγή σειράς · Παρατεταμένο OK σε εφαρμογή ή widget: Move/Remove/Add · Βασισμένο στην ιδέα του tvOS-Launcher (techgenius1) · Apache License 2.0",10,false,dark?Color.argb(175,255,255,255):fg());
  lic.setGravity(Gravity.CENTER);lic.setSingleLine(true);
  FrameLayout.LayoutParams lp=new FrameLayout.LayoutParams(-1,-2);lp.gravity=Gravity.BOTTOM;lp.setMargins(dp(18),0,dp(18),dp(5));
  root.addView(lic,lp);
  // v7.28: pinned now-playing bar, fixed at the very bottom of
  // the home screen (over the footer line while something
  // plays) - widget/dock scrolling can never carry it away.
  pinnedHome=tv("",15,true,Color.argb(245,248,251,255));
  pinnedHome.setGravity(Gravity.CENTER);pinnedHome.setSingleLine(true);
  pinnedHome.setPadding(dp(16),dp(4),dp(16),dp(4));
  pinnedHome.setBackground(glass(false));
  pinnedHome.setFocusable(false);pinnedHome.setClickable(false);
  pinnedHome.setElevation(80f);makeMarquee(pinnedHome);
  FrameLayout.LayoutParams pp=new FrameLayout.LayoutParams(-1,dp(30));
  pp.gravity=Gravity.BOTTOM;pp.setMargins(dp(150),0,dp(150),dp(2));
  root.addView(pinnedHome,pp);
  updatePinnedPlayer();

  if(softTheme()){View dim=new View(this);dim.setBackgroundColor(Color.argb(46,0,0,0));dim.setClickable(false);dim.setFocusable(false);dim.setElevation(60f);
   root.addView(dim,new FrameLayout.LayoutParams(-1,-1));}
  topRow.setElevation(40f);
  setContentView(root);
  tickOnce();
  dockScroll.postDelayed(()->{if(dockView.getChildCount()>0)dockView.getChildAt(0).requestFocus();},300);
  lastKeyAt=System.currentTimeMillis();startCardRotation();
 }

 TextView widget(LinearLayout parent,String id,String glyph,String title,int accent,String body,View.OnClickListener cb){
  LinearLayout card=new LinearLayout(this);card.setOrientation(LinearLayout.VERTICAL);card.setPadding(dp(10),dp(7),dp(10),dp(7));card.setBackground(glass(false));
  LinearLayout head=row();
  TextView badge=tv(glyph,15,true,Color.WHITE);badge.setGravity(Gravity.CENTER);
  GradientDrawable bgd=grad(new int[]{lighten(accent,28),accent,darken(accent,42)},18);bgd.setStroke(1,Color.argb(110,255,255,255));badge.setBackground(bgd);
  head.addView(badge,new LinearLayout.LayoutParams(dp(28),dp(28)));
  TextView t=tv((id.equals(moveWidgetId)?"⇄ ":"")+title,10.5f,true,dark?Color.argb(235,235,244,255):fg());t.setLetterSpacing(0.01f);t.setSingleLine(true);makeMarquee(t);
  LinearLayout.LayoutParams tp=new LinearLayout.LayoutParams(0,-2,1);tp.setMargins(dp(9),0,0,0);head.addView(t,tp);
  TextView chev=tv("›",16,false,dark?Color.argb(150,220,235,255):fg());head.addView(chev);
  card.addView(head);
  View rule=new View(this);rule.setVisibility(View.GONE);rule.setBackgroundColor(dark?Color.argb(52,255,255,255):Color.argb(55,20,60,110));
  LinearLayout.LayoutParams rp=new LinearLayout.LayoutParams(-1,1);rp.setMargins(0,dp(9),0,dp(8));card.addView(rule,rp);
  TextView b=tv("",13,false,dark?Color.argb(242,248,251,255):fg());b.setText(bcColored(body));
  b.setTypeface(Typeface.create("sans-serif",Typeface.NORMAL));b.setLineSpacing(2f,1.15f);
  b.setMaxLines(3);b.setEllipsize(android.text.TextUtils.TruncateAt.END);b.setVisibility(View.GONE);
  if(id.equals("library")){
   LinearLayout brow=row();brow.setGravity(Gravity.CENTER_VERTICAL);
   libCardImg=new ImageView(this);
   libCardImg.setScaleType(ImageView.ScaleType.CENTER_CROP);
   GradientDrawable pig=grad(new int[]{Color.rgb(192,132,252),Color.rgb(120,70,180)},10);
   libCardImg.setBackground(pig);
   LinearLayout.LayoutParams pip=new LinearLayout.LayoutParams(dp(34),dp(48));
   pip.setMargins(0,0,dp(9),0);brow.addView(libCardImg,pip);
   brow.addView(b,new LinearLayout.LayoutParams(0,-2,1));
   card.addView(brow);
   String pu=libCardPosterUrl();if(!pu.isEmpty())mmLoadImg(libCardImg,pu);
  }else card.addView(b);
  LinearLayout.LayoutParams p=new LinearLayout.LayoutParams(dp(138),dp(54));p.setMargins(dp(4),dp(3),dp(4),dp(3));parent.addView(card,p);
  card.setTag("widget:"+id);
  if(id.equals(moveWidgetId)){card.setScaleX(1.08f);card.setScaleY(1.08f);
   GradientDrawable mg=glass(true);mg.setStroke(5,Color.rgb(52,211,153));card.setBackground(mg);}
  card.setOnClickListener(v->{if(moveWidgetId!=null){stopWidgetMove();return;}cb.onClick(v);});
  card.setOnLongClickListener(v->{widgetMenu(id);return true;});
  focusFx(card,()->{if(id.equals(moveWidgetId)){GradientDrawable mg=glass(true);mg.setStroke(5,Color.rgb(52,211,153));card.setBackground(mg);}else card.setBackground(glass(card.isFocused()));},1.05f);
  return b;
 }
 String[] defaultWidgetOrder(){return new String[]{"library","tvguide","news","sportnews","score","cal","remind","weather","nameday","mem"};}
 // v7.11: spaces/podcast are KNOWN widgets (addable/removable/
 // movable) but NOT in the default order (user: «Να μην είναι default»)
 String[] knownWidgets(){return new String[]{"library","tvguide","news","sportnews","score","cal","remind","weather","nameday","mem","spaces","podcast"};}
 List<String> loadWidgetOrder(){
  // v3.2: a saved order is exact — a widget missing from it was
  // removed by the user (Remove) and stays removed until added back.
  List<String> known=Arrays.asList(knownWidgets());List<String> out=new ArrayList<>();
  if(!sp.contains("widgetorder"))out.addAll(Arrays.asList(defaultWidgetOrder()));
  else{
   String raw=sp.getString("widgetorder","");
   if(raw!=null&&!raw.isEmpty())for(String id:raw.split(","))if(known.contains(id)&&!out.contains(id))out.add(id);
   if(out.isEmpty())out.addAll(Arrays.asList(defaultWidgetOrder()));
  }
  // v7.61: notes widget useless on TV (user) -> nameday in
  // its place; saved note text itself is NOT deleted.
  if(sp.contains("widgetorder")&&sp.getString("widgetorder","").contains("note")&&!out.contains("nameday")){
   String[] rawIds=sp.getString("widgetorder","").split(",");
   int ni=-1;for(int k=0;k<rawIds.length;k++)if(rawIds[k].equals("note"))ni=k;
   out.add(Math.max(0,Math.min(ni<0?out.size():ni,out.size())),"nameday");
   StringBuilder sb3=new StringBuilder();
   for(String id3:out){if(sb3.length()>0)sb3.append(",");sb3.append(id3);}
   sp.edit().putString("widgetorder",sb3.toString()).apply();}
  // v7.0: library TRULY first + visible. The v6.7-v6.9 one-time
  // flags could already be set while library66 was OFF or library
  // was missing from the saved order, so it never appeared (user
  // screenshot v6.9: weather first, no library). Force ON once,
  // then pin it first on EVERY load while ON - no flag, no saved
  // order and no scroll position can hide it. Removing the widget
  // or Settings OFF still hides it (removeWidget sets library66
  // false), and Add/Settings ON brings it back first.
  if(!sp.getBoolean("libWidget70",false))
   sp.edit().putBoolean("library66",true).putBoolean("libWidget70",true).apply();
  // v7.4: library is MOVABLE like every widget (user 16/12: it was
  // pinned first, Move did nothing). Respect the saved order; only
  // if it is ON but missing from the order, put it first so it is
  // visible. Once moved, the saved position sticks.
  if(sp.getBoolean("library66",true)&&!out.contains("library"))out.add(0,"library");
  // v7.40: Πρόγραμμα TV present by default; existing installs get
  // it once (after library), removal afterwards is respected.
  if(!sp.getBoolean("tvguide740",false)){
   if(sp.contains("widgetorder")&&!out.contains("tvguide")){
    int li=out.indexOf("library");out.add(li>=0?li+1:0,"tvguide");
    StringBuilder sb2=new StringBuilder();
    for(String id2:out){if(sb2.length()>0)sb2.append(",");sb2.append(id2);}
    sp.edit().putString("widgetorder",sb2.toString()).apply();}
   sp.edit().putBoolean("tvguide740",true).apply();}
  return out;
 }
 String widgetName(String id){
  if(id.equals("news"))return "Ειδήσεις";
  if(id.equals("library"))return "Βιβλιοθήκη";
  if(id.equals("tvguide"))return "Πρόγραμμα TV";
  if(id.equals("nameday"))return "Εορτολόγιο";
  if(id.equals("cal"))return "Ημερολόγιο";
  if(id.equals("mem"))return "Μνήμη";
  if(id.equals("score"))return "Live σκορ";
  if(id.equals("sportnews"))return "Αθλητικές ειδήσεις";
  if(id.equals("weather"))return "Καιρός";
  if(id.equals("remind"))return "Υπενθυμίσεις";
  if(id.equals("spaces"))return "Ελληνικά Spaces";
  if(id.equals("podcast"))return "Ελληνικά Podcast";
  return id;
 }

 // v7.13 functional add-on cards (user): content rotates inside
 // the card like the podcast tile - headlines, matches, weather,
 // library titles, live Spaces. Rotation pauses for the focused
 // card. The app dock itself never moves on its own.
 String newsCardBody(List<NewsItem> list,String full){
  if(list==null||list.isEmpty())return firstLines(full,2);
  int n=list.size(),a=Math.floorMod(cardTick,n);
  StringBuilder sb=new StringBuilder();
  for(int i=0;i<Math.min(2,n);i++){
   if(i>0)sb.append("\n");
   sb.append("• ").append(list.get((a+i)%n).title);
  }
  return sb.toString();
 }
 String scoreCardBody(){
  if(scoreList==null||scoreList.isEmpty())return firstLines(fullScores,3);
  int n=scoreList.size(),a=Math.floorMod(cardTick*3,n);
  StringBuilder sb=new StringBuilder();
  for(int i=0;i<Math.min(3,n);i++){
   if(i>0)sb.append("\n");
   sb.append(scoreList.get((a+i)%n).title);
  }
  return sb.toString();
 }
 String weatherCardBody(){
  String[] lines=fullWeather.split("\n");
  List<String> ls=new ArrayList<>();
  for(String l:lines)if(!l.trim().isEmpty())ls.add(l.trim());
  if(ls.size()<=2)return firstLines(fullWeather,2);
  int a=Math.floorMod(cardTick,ls.size());
  return ls.get(a)+"\n"+ls.get((a+1)%ls.size());
 }
 String libCardBody(){
  if(libItems==null||libItems.isEmpty())return libWidgetBody();
  List<String[]> titles=new ArrayList<>();
  Set<String> seenT=new HashSet<>();
  for(String[] it:libItems)if(it.length>6&&!it[6].equals("APP")
   &&seenT.add(normText(it[0])+"|"+it[6]+"|"+it[1]))titles.add(it);
  if(titles.isEmpty())return libWidgetBody();
  int a=Math.floorMod(cardTick,titles.size());
  String[] it=titles.get(a);
  StringBuilder sb=new StringBuilder();
  sb.append("🎬 ").append(it[0]);
  if(it.length>2&&!it[2].isEmpty())sb.append("\n").append(it[2]);
  if(it.length>6&&!it[6].isEmpty())sb.append(" · ").append(it[6]);
  if(it.length>1&&!it[1].isEmpty())sb.append(" · ").append(it[1]);
  if(titles.size()>1)sb.append("\n▸ ").append(titles.get((a+1)%titles.size())[0]);
  return sb.toString();
 }
 String libCardPosterUrl(){
  if(libItems==null||libItems.isEmpty())return "";
  List<String[]> titles=new ArrayList<>();
  Set<String> seenT=new HashSet<>();
  for(String[] it:libItems)if(it.length>6&&!it[6].equals("APP")
   &&seenT.add(normText(it[0])+"|"+it[6]+"|"+it[1]))titles.add(it);
  if(titles.isEmpty())return "";
  String[] it=titles.get(Math.floorMod(cardTick,titles.size()));
  // poster url is stored in the row (index 5 in JustWatch rows)
  for(int i=5;i<it.length;i++)
   if(it[i]!=null&&it[i].startsWith("http")
     &&(it[i].contains(".jpg")||it[i].contains(".png")||it[i].contains("poster")))
    return it[i];
  return "";
 }
 void maybeScanSpacesCard(){
  if(!mmSpaces.isEmpty())return;
  if(System.currentTimeMillis()-spacesCardScanAt<5*60*1000)return;
  spacesCardScanAt=System.currentTimeMillis();
  mmLoadSpaces(()->{if(wSpaces!=null)wSpaces.setText(bcColored(spacesWidgetBody()));});
 }
 boolean cardFocused(String id){
  View f=getCurrentFocus();
  return f!=null&&("widget:"+id).equals(f.getTag());
 }
 // v7.14 (user): LIVE matches at the VERY TOP of the broadcasts
 // panel, upcoming below. If many do not fit, the upcoming ones
 // cycle periodically in the slots under the pinned live lines.
 // v7.17 (user): broadcasts are MATCHES ONLY, no shows
 // (e.g. BACK2ΜΠΑΚ). A match title joins two sides with a dash
 // or vs; known show words are always excluded. Races/finals
 // without two sides still count as contests.
 boolean bcIsShow(String all){
  String[] shows={"back2","εκπομπ","show","studio","pregame","pre-game",
   "postgame","post-game","magazine","highlights","στιγμιοτ","στιγμιότ",
   "talk","συνέντευξ","συνεντευξ","ντοκιμαντ","documentary","replay",
   "επανάληψ","επαναληψ","μαγνητοσκοπ","press conference","κλήρωση","κληρωση",
   "τηλεμαραθ","united with","δελτίο","δελτιο"};
  for(String k:shows)if(all.contains(k))return true;
  return false;
 }
 boolean bcIsMatch(String comp,String title,String channel){
  String all=((comp==null?"":comp)+" "+(title==null?"":title)+" "+(channel==null?"":channel)).toLowerCase(new Locale("el"));
  if(bcIsShow(all))return false;
  String t=title==null?"":title;
  // v7.18: Athletiko joins the two teams with a DOUBLE SPACE and
  // no dash («Παναθηναϊκός  Ερυθρός Αστέρας») - that is a match.
  if(t.matches(".*\\s{2,}.*")
   ||t.contains(" \u2013 ")||t.contains(" - ")||t.contains(" \u2014 ")
   ||t.toLowerCase(new Locale("el")).contains(" vs ")
   ||t.toLowerCase(new Locale("el")).contains(" vs. "))return true;
  String[] events={"grand prix","formula 1","formula1","motogp","moto gp",
   "αγώνας","αγωνας","τελικός","τελικος","qualifying","κατατακτ"};
  for(String e:events)if(all.contains(e))return true;
  // v7.62: Athletiko titles may join teams with a SINGLE space
  // («Νιου Γιορκ Νικς Σαν Αντόνιο Σπερς», no dash) - a multiword
  // title under a competition heading is a match. Shows were
  // already excluded above. This was emptying the panel
  // («Κανένας αγώνας τώρα») while tomorrow had games.
  if(t.trim().split("\\s+").length>=2
   &&comp!=null&&!comp.trim().isEmpty())return true;
  return false;
 }
 boolean bcLineIsMatch(String l){
  if(l==null)return false;
  String low=l.toLowerCase(new Locale("el"));
  if(bcIsShow(low))return false;
  int i=l.lastIndexOf(" \u00b7 ");
  String teams=i>=0?l.substring(i+3):l;
  if(teams.contains(" \u2013 ")||teams.contains(" - ")||teams.contains(" \u2014 ")
   ||teams.matches(".*\\s{2,}.*")
   ||teams.toLowerCase(new Locale("el")).contains(" vs "))return true;
  // v7.18: cached lines collapse the Athletiko double space to one
  // («Παναθηναϊκός Ερυθρός Αστέρας», no dash) - multiword teams
  // are a match; single-word titles (BACK2ΜΠΑΚ) are not. Show
  // words were already excluded above.
  if(teams.trim().split("\\s+").length>=2)return true;
  String[] events={"grand prix","formula","motogp","αγώνας","αγωνας","τελικός","τελικος"};
  for(String e:events)if(low.contains(e))return true;
  return false;
 }
 String bcMatchesOnlyText(String txt){
  if(txt==null)return "";
  if(txt.startsWith("Φόρτωση")||txt.startsWith("Μεταδόσεις μη")||txt.startsWith("Η πηγή")||txt.startsWith("Δεν υπάρχουν"))return txt;
  StringBuilder sb=new StringBuilder();
  for(String l:txt.split("\n")){
   if(l.trim().isEmpty()||!bcLineIsMatch(l))continue;
   if(sb.length()>0)sb.append("\n");
   sb.append(l);
  }
  return sb.length()>0?sb.toString():"Κανένας αγώνας τώρα";
 }
 String bcWindow(){
  // v7.62: panel from structured parsed items when available,
  // never re-filtered as text (text filter could empty it).
  if(bcList!=null&&!bcList.isEmpty()){
   StringBuilder sb=new StringBuilder();
   int n=Math.min(5,bcList.size());
   for(int i=0;i<n;i++){if(sb.length()>0)sb.append("\n");sb.append(bcLine(bcList.get(i)));}
   return sb.toString();
  }
  // v7.16 (user): broadcasts STATIC - no auto-scroll/cycling.
  // Live on top, upcoming below, finished never shown; the
  // full list opens inside the panel with OK.
  String[] a=fullBroadcasts.split("\n");
  java.util.List<String> live=new java.util.ArrayList<>();
  java.util.List<String> up=new java.util.ArrayList<>();
  for(String l:a){
   if(l.trim().isEmpty())continue;
   if(!fullBroadcasts.startsWith("Φόρτωση")&&!bcLineIsMatch(l))continue;
   if(l.contains("🔴 LIVE"))live.add(l);else up.add(l); // finished last in up
  }
  StringBuilder sb=new StringBuilder();
  int lc=0;
  for(String l:live){
   if(lc>=5)break;lc++;
   if(sb.length()>0)sb.append("\n");
   sb.append(l);
  }
  int shown=live.size()>=5?5:live.size();
  for(String l:up){
   if(shown>=8)break;
   if(sb.length()>0)sb.append("\n");
   sb.append(l);shown++;
  }
  return sb.length()>0?sb.toString():((fullBroadcasts.startsWith("Φόρτωση")||fullBroadcasts.startsWith("Η πηγή")||fullBroadcasts.startsWith("Δεν υπάρχουν")||fullBroadcasts.startsWith("Μεταδόσεις μη"))?firstLines(fullBroadcasts,5):"Κανένας αγώνας τώρα");
 }
 void updateBcPanel(){
  if(bcRowViews==null||bcRowViews[0]==null)return;
  String[] a=bcWindow().split("\n");
  for(int i=0;i<bcRowViews.length;i++){
   LinearLayout brow=bcRowViews[i];if(brow==null)continue;
   if(i<a.length&&!a[i].trim().isEmpty()){
    brow.setVisibility(View.VISIBLE);
    String line=bcPlain(a[i]);
    String[] parts=line.split(" · ",3);
    String channel="",when="",teams=line;
    if(parts.length==3){channel=bcChannel(parts[0].trim());when=parts[1].trim();teams=parts[2].trim();} // v7.66 clean cached garbage too
    else if(parts.length==2){when=parts[0].trim();teams=parts[1].trim();}
    boolean fav=teams.endsWith("★");
    boolean logoDark=sp.getBoolean("logo_dark",true);
    // v7.71: ONLY the channel, whole, one adaptive line
    if(bcBadgeViews[i]!=null){
     GradientDrawable plate=new GradientDrawable();plate.setCornerRadius(dp(8));
     if(logoDark){plate.setColor(Color.argb(225,24,32,44));plate.setStroke(1,Color.argb(90,255,255,255));}
     else{plate.setColor(Color.argb(238,236,241,245));plate.setStroke(1,Color.argb(70,20,40,70));}
     bcBadgeViews[i].setBackground(plate);
    }
    if(bcChanViews[i]!=null){
     bcChanViews[i].setText(channel);
     bcChanViews[i].setTextSize(channel.length()<=11?12.5f:channel.length()<=14?11.5f:channel.length()<=17?10.5f:channel.length()<=20?9.5f:8.5f);
     bcChanViews[i].setTextColor(logoDark?Color.rgb(241,245,249):Color.rgb(20,30,45));
    }
    if(bcIconViews[i]!=null){
     bcIconViews[i].setText(bcColored(when.replace("🔴 ","")));
     bcIconViews[i].setTextColor(when.contains("LIVE")?Color.rgb(248,113,113)
       :when.startsWith("Τελικό")?Color.rgb(251,191,36)
       :(dark?Color.argb(235,226,232,240):fg()));
    }
    if(bcTeamViews[i]!=null){
     bcTeamViews[i].setTextSize(teams.length()<=30?15f:teams.length()<=40?13.5f:12f); // v7.66 fit static
     bcTeamViews[i].setText(teams);
     bcTeamViews[i].setTextColor(fav?Color.rgb(74,222,128)
       :(dark?Color.argb(242,248,251,255):fg()));
     bcTeamViews[i].setSelected(false);
    }
    brow.setBackground(fav?grad(new int[]{Color.argb(70,22,101,52),Color.argb(45,20,83,45)},12):null);
   }else{
    if(bcIconViews[i]!=null)bcIconViews[i].setText("");
    if(bcTeamViews[i]!=null)bcTeamViews[i].setText("");
    if(bcChanViews[i]!=null)bcChanViews[i].setText("");
    brow.setVisibility(View.GONE);
   }
  }
 }
 void startCardRotation(){
  if(cardRotOn)return;cardRotOn=true;
  cardHandler.postDelayed(new Runnable(){public void run(){
   try{
    if(widgetRow!=null){
     cardTick++;
     if(wNews!=null&&!cardFocused("news"))
      wNews.setText(bcColored(newsCardBody(newsList,fullNews)));
     if(wSportNews!=null&&!cardFocused("sportnews"))
      wSportNews.setText(bcColored(newsCardBody(sportList,fullSportNews)));
     if(wScore!=null&&!cardFocused("score"))
      wScore.setText(bcColored(scoreCardBody()));
     if(wWeather!=null&&!cardFocused("weather"))
      wWeather.setText(bcColored(weatherCardBody()));
     if(wLibrary!=null&&!cardFocused("library")){
      wLibrary.setText(bcColored(libCardBody()));
      if(libCardImg!=null){String pu=libCardPosterUrl();
       if(!pu.isEmpty())mmLoadImg(libCardImg,pu);}
     }
     if(wSpaces!=null&&!cardFocused("spaces"))
      wSpaces.setText(bcColored(spacesWidgetBody()));
     // v7.28: home Spaces card auto-refreshes every 2.5 min too
     // (background; audio untouched). Panel has its own timer.
     if(wSpaces!=null&&!mmSpacesPanelOpen&&!mmSpacesBusy
       &&System.currentTimeMillis()-mmSpacesLastLoadAt>=MM_SPACES_REFRESH_MS)
      mmSpacesAutoRefresh();
     updatePinnedPlayer(); // v7.28 safety refresh
     mmCheckFavSpaces(); // v7.15 throttled ~3min inside
     if(wPodCard!=null&&!cardFocused("podcast")
       &&!(mmPlaying&&mmKind.equals("pod")))
      wPodCard.setText(bcColored(podcastWidgetBody()));
    }
    // v7.16: broadcasts panel is static, never cycles.
   }catch(Exception e){}
   cardHandler.postDelayed(this,6000);
  }},6000);
 }
 void widgetMenu(final String id){
  showList(widgetName(id),new String[]{"⇄ Μετακίνηση (Move)","✕ Αφαίρεση (Remove)","＋ Προσθήκη widget"},w->{
   if(w==0)startWidgetMove(id);
   else if(w==1)removeWidget(id);
   else addWidgetDialog();
  });
 }
 void removeWidget(String id){
  if(id.equals("library"))sp.edit().putBoolean("library66",false).apply();
  List<String> order=loadWidgetOrder();int i=order.indexOf(id);
  order.remove(id);saveWidgetOrder(order);
  if(id.equals(moveWidgetId))moveWidgetId=null;
  String focus=order.isEmpty()?"__add":order.get(Math.max(0,Math.min(i,order.size()-1)));
  renderWidgets(focus,true);
  Toast.makeText(this,"Το widget αφαιρέθηκε. Για να το ξαναπροσθέσετε: «＋ Widget» στο τέλος της σειράς, ή ⚙ Ρυθμίσεις → «Προσθήκη widget»",Toast.LENGTH_LONG).show();
 }
 void addWidgetDialog(){
  List<String> order=loadWidgetOrder();List<String> cand=new ArrayList<>();
  for(String id:knownWidgets())if(!order.contains(id))cand.add(id);
  if(cand.isEmpty()){Toast.makeText(this,"Όλα τα widgets είναι ήδη στην οθόνη",Toast.LENGTH_SHORT).show();return;}
  String[] names=new String[cand.size()];for(int i=0;i<cand.size();i++)names[i]=widgetName(cand.get(i));
  showList("Προσθήκη widget",names,w->{
   List<String> o=loadWidgetOrder();String id=cand.get(w);
   if(id.equals("library")){sp.edit().putBoolean("library66",true).apply();
    if(!o.contains(id))o.add(id);}
   else if(!o.contains(id))o.add(id);
   saveWidgetOrder(o);renderWidgets(id,true);
   Toast.makeText(this,"Το widget προστέθηκε — παρατεταμένο OK για Move/Remove",Toast.LENGTH_LONG).show();
  });
 }
 void saveWidgetOrder(List<String> order){
  StringBuilder sb=new StringBuilder();for(String id:order){if(sb.length()>0)sb.append(",");sb.append(id);}
  sp.edit().putString("widgetorder",sb.toString()).apply();
 }
 void renderWidgets(final String focusId,final boolean focus){
  if(widgetRow==null)return;
  widgetRow.removeAllViews();
  for(String id:loadWidgetOrder()){
   if(id.equals("library")){if(sp.getBoolean("library66",true))wLibrary=widget(widgetRow,id,"🎬","ΒΙΒΛΙΟΘΗΚΗ",Color.rgb(192,132,252),libCardBody(),v->showLibraryPanel());}
   else if(id.equals("tvguide"))wTvGuide=widget(widgetRow,id,"📺","ΠΡΟΓΡΑΜΜΑ TV",Color.rgb(217,70,239),tgCardBody(),v->showTvGuide());
   else if(id.equals("news"))wNews=widget(widgetRow,id,"≡","ΕΙΔΗΣΕΙΣ",Color.rgb(64,156,255),newsCardBody(newsList,fullNews),v->showNews("Ειδήσεις",newsList,fullNews));
   else if(id.equals("nameday"))wNote=widget(widgetRow,id,"🎂","ΕΟΡΤΟΛΟΓΙΟ",Color.rgb(245,176,65),namedayBody(),v->showText("Εορτολόγιο",namedayDetail()));
   else if(id.equals("cal"))wCal=widget(widgetRow,id,"▦","ΗΜΕΡΟΛΟΓΙΟ",Color.rgb(255,105,97),firstLines(fullGoogle,3),v->showGoogle());
   else if(id.equals("mem"))wMem=widget(widgetRow,id,"◔","ΜΝΗΜΗ",Color.rgb(45,212,191),memText(),v->showMemory());
   else if(id.equals("score"))wScore=widget(widgetRow,id,"●","LIVE ΣΚΟΡ",Color.rgb(52,211,153),scoreCardBody(),v->showScores());
   else if(id.equals("sportnews"))wSportNews=widget(widgetRow,id,"⚽","ΑΘΛ. ΕΙΔΗΣΕΙΣ",Color.rgb(34,197,94),newsCardBody(sportList,fullSportNews),v->showNews("Αθλητικές ειδήσεις",sportList,fullSportNews));
   else if(id.equals("weather"))wWeather=widget(widgetRow,id,"☁","ΚΑΙΡΟΣ",Color.rgb(96,200,255),weatherCardBody(),v->showText("Καιρός",fullWeather));
   else if(id.equals("remind"))wRemind=widget(widgetRow,id,"⏰","ΥΠΕΝΘΥΜΙΣΕΙΣ",Color.rgb(245,176,65),remindBody(),v->showReminders());
   else if(id.equals("spaces")){wSpaces=widget(widgetRow,id,"🇬🇷","SPACES",Color.rgb(56,189,248),spacesWidgetBody(),v->showSpacesPanel());maybeScanSpacesCard();}
   else if(id.equals("podcast")){
    if(mmPlaying&&mmKind.equals("pod"))podcastPlayingTile();
    else wPodCard=widget(widgetRow,id,"🎙️","PODCAST",Color.rgb(244,114,182),podcastWidgetBody(),v->showPodcastPanel());
   }
  }
  // + tile so a removed widget can always be added back
  LinearLayout addCard=new LinearLayout(this);addCard.setOrientation(LinearLayout.VERTICAL);
  addCard.setGravity(Gravity.CENTER);addCard.setPadding(dp(10),dp(11),dp(10),dp(11));addCard.setBackground(glass(false));
  TextView plus=tv("＋",26,true,dark?Color.argb(235,190,230,255):fg());plus.setGravity(Gravity.CENTER);addCard.addView(plus);
  TextView addT=tv("Widget",12,true,dark?Color.argb(225,235,244,255):fg());addT.setGravity(Gravity.CENTER);addCard.addView(addT);
  LinearLayout.LayoutParams addP=new LinearLayout.LayoutParams(dp(72),dp(54));addP.setMargins(dp(4),dp(3),dp(4),dp(3));
  widgetRow.addView(addCard,addP);
  addCard.setTag("widgetadd");
  addCard.setOnClickListener(v->{if(moveWidgetId!=null){stopWidgetMove();return;}addWidgetDialog();});
  addCard.setOnLongClickListener(v->{addWidgetDialog();return true;});
  focusFx(addCard,()->addCard.setBackground(glass(addCard.isFocused())));
  if(focusId==null&&widgetScroll!=null)widgetScroll.post(()->widgetScroll.scrollTo(0,0));
  if(focus&&focusId!=null){
   for(int i=0;i<widgetRow.getChildCount();i++){
    final View f=widgetRow.getChildAt(i);
    if(("widget:"+focusId).equals(f.getTag())||("widgetadd".equals(f.getTag())&&"__add".equals(focusId))){
     widgetRow.postDelayed(()->{f.requestFocus();if(widgetScroll!=null)widgetScroll.smoothScrollTo(Math.max(0,f.getLeft()-80),0);},170);
     break;
    }
   }
  }
 }
 void startWidgetMove(String id){
  moveId=null;moveWidgetId=id;renderWidgets(id,true);
  Toast.makeText(this,"Μετακίνηση widget: ◀ ▶ για θέση · OK για αποθήκευση",Toast.LENGTH_LONG).show();
 }
 void stopWidgetMove(){
  String id=moveWidgetId;moveWidgetId=null;renderWidgets(id,true);
  Toast.makeText(this,"Η σειρά των widgets αποθηκεύτηκε",Toast.LENGTH_SHORT).show();
 }
 void moveWidget(int dir){
  if(moveWidgetId==null)return;
  List<String> order=loadWidgetOrder();int i=order.indexOf(moveWidgetId);int j=i+dir;
  if(i<0||j<0||j>=order.size())return;
  Collections.swap(order,i,j);saveWidgetOrder(order);renderWidgets(moveWidgetId,true);
 }
 Button tile(String label,int color,View.OnClickListener cb){
  Button b=new Button(this);b.setText(label);b.setTextSize(15);b.setSingleLine(true);b.setAllCaps(false);b.setTypeface(Typeface.create("sans-serif-medium",Typeface.BOLD));
  b.setTextColor(label.equals("STAR")?Color.rgb(30,20,0):Color.WHITE);
  b.setShadowLayer(6,0,2,Color.argb(140,0,0,0));b.setPadding(dp(8),dp(6),dp(8),dp(6));b.setIncludeFontPadding(true);
  final int c=color;
  Runnable bg=()->{GradientDrawable g=grad(new int[]{lighten(c,42),c,darken(c,36)},30);g.setStroke(b.isFocused()?5:2,b.isFocused()?Color.WHITE:Color.argb(90,255,255,255));b.setBackground(g);};
  bg.run();b.setOnClickListener(cb);focusFx(b,bg);
  LinearLayout.LayoutParams p=new LinearLayout.LayoutParams(dp(116),dp(50));p.setMargins(dp(5),dp(3),dp(5),dp(3));b.setLayoutParams(p);
  return b;
 }
 View dockTile(String label,int color,Drawable icon,View.OnClickListener cb){
  return dockTile(label,color,icon,null,cb);
 }
 // v4.3: wide 16:9 TV-banner tiles. Use the app's real Android TV
 // banner when it provides one (full-bleed, label overlaid); else a
 // wide brand-colour tile with large icon left + name right.
 // v7.12 dock redesign, v7.13 clean (user): smaller tiles, more
 // apps per row, logo/banner + name ONCE, no info line, dock
 // fixed - never auto-scrolls, manual D-pad only.
 View dockTile(String label,int color,Drawable icon,Drawable banner,View.OnClickListener cb){
  return dockTile(label,color,icon,banner,"",cb);
 }
 View dockTile(String label,int color,Drawable icon,Drawable banner,String pkg,View.OnClickListener cb){
  // v7.15 (user): ONLY logos/banners on the dock, NO name text
  // underneath («μόνο τα σήματα»). Name lives in the long-OK
  // menu title + contentDescription. Shorter tiles.
  FrameLayout b=new FrameLayout(this);
  final int c=color;
  boolean moving=label.startsWith("⇄");
  String cleanLabel=label.replace("⇄ ","").trim();
  b.setContentDescription(cleanLabel);
  if(banner!=null){
   ImageView iv=new ImageView(this);iv.setImageDrawable(banner);
   iv.setScaleType(ImageView.ScaleType.CENTER_CROP);
   b.addView(iv,new FrameLayout.LayoutParams(-1,-1));
  }else if(icon!=null){
   ImageView iv=new ImageView(this);iv.setImageDrawable(icon);
   iv.setScaleType(ImageView.ScaleType.FIT_CENTER);
   FrameLayout.LayoutParams ip=new FrameLayout.LayoutParams(dp(42),dp(42));
   ip.gravity=Gravity.CENTER;b.addView(iv,ip);
  }else{
   // add / apps tiles: symbol only, no words
   String glyph=cleanLabel.startsWith("＋")?"＋":cleanLabel.startsWith("▦")?"▦":"●";
   TextView t=tv(glyph,26,true,Color.WHITE);t.setGravity(Gravity.CENTER);
   t.setShadowLayer(5,0,2,Color.argb(150,0,0,0));
   FrameLayout.LayoutParams tp=new FrameLayout.LayoutParams(-1,-1);
   tp.gravity=Gravity.CENTER;b.addView(t,tp);
  }
  if(moving){
   TextView mv=tv("⇄",16,true,Color.WHITE);mv.setGravity(Gravity.CENTER);
   mv.setBackground(grad(new int[]{Color.argb(220,14,138,74),Color.argb(220,10,100,54)},14));
   FrameLayout.LayoutParams mp=new FrameLayout.LayoutParams(dp(30),dp(26));
   mp.gravity=Gravity.TOP|Gravity.END;mp.setMargins(0,dp(4),dp(4),0);
   b.addView(mv,mp);
  }
  // v7.31: app name pill, visible ONLY while this tile is
  // focused (dock stays logos-only otherwise, v7.15).
  TextView nm=tv(cleanLabel,11,true,Color.WHITE);
  nm.setGravity(Gravity.CENTER);nm.setSingleLine(true);
  nm.setEllipsize(android.text.TextUtils.TruncateAt.END);
  nm.setMaxWidth(dp(112));nm.setPadding(dp(8),dp(2),dp(8),dp(2));
  nm.setBackground(grad(new int[]{Color.argb(225,8,16,34),Color.argb(225,8,16,34)},16));
  nm.setAlpha(0f);nm.setFocusable(false);nm.setClickable(false);
  FrameLayout.LayoutParams np=new FrameLayout.LayoutParams(-2,-2);
  np.gravity=Gravity.BOTTOM|Gravity.CENTER_HORIZONTAL;
  np.setMargins(dp(4),0,dp(4),dp(4));b.addView(nm,np);
  b.setClipToOutline(true);
  b.setOutlineProvider(new ViewOutlineProvider(){
   public void getOutline(View v,android.graphics.Outline o){
    o.setRoundRect(0,0,v.getWidth(),v.getHeight(),dp(14));}});
  Runnable bg=()->{
   GradientDrawable g=grad(new int[]{lighten(c,42),c,darken(c,36)},28);
   g.setStroke(b.isFocused()?6:2,b.isFocused()?Color.WHITE:Color.argb(90,255,255,255));
   b.setBackground(g);b.setForeground(null);};
  bg.run();b.setOnClickListener(cb);
  // v7.31: selected dock tile grows ~15% smoothly, white frame,
  // raised above neighbours, name pill fades in. Visual scale
  // only - layout untouched, neighbours never move.
  b.setFocusable(true);b.setFocusableInTouchMode(false);
  b.setOnFocusChangeListener((view,f)->{
   view.animate().scaleX(f?1.15f:1f).scaleY(f?1.15f:1f)
    .setDuration(200).setInterpolator(new OvershootInterpolator(1.2f)).start();
   view.setElevation(f?24f:0f);
   nm.animate().alpha(f?1f:0f).setDuration(160).start();
   bg.run();
  });
  LinearLayout.LayoutParams p=new LinearLayout.LayoutParams(dp(124),dp(56));
  p.setMargins(dp(4),dp(3),dp(4),dp(3));b.setLayoutParams(p);
  return b;
 }
 Drawable splitTvIcon(){
  // v7.30: own split-screen mark for the Split TV dock tile when
  // the app (and its real icon/banner) is not installed.
  Bitmap b=Bitmap.createBitmap(168,168,Bitmap.Config.ARGB_8888);
  Canvas cv=new Canvas(b);Paint pt=new Paint(Paint.ANTI_ALIAS_FLAG);
  pt.setColor(Color.rgb(16,42,86));
  cv.drawRoundRect(new RectF(6,26,162,142),22,22,pt);
  pt.setColor(Color.rgb(226,0,116));
  cv.drawRoundRect(new RectF(16,36,80,132),14,14,pt);
  pt.setColor(Color.rgb(108,27,209));
  cv.drawRoundRect(new RectF(88,36,152,132),14,14,pt);
  pt.setColor(Color.WHITE);
  cv.drawRect(81,36,87,132,pt);
  pt.setTextSize(30);pt.setFakeBoldText(true);pt.setTextAlign(Paint.Align.CENTER);
  cv.drawText("2",48,102,pt);cv.drawText("2",120,102,pt);
  return new BitmapDrawable(getResources(),b);
 }
 Drawable realBanner(String pkg){
  if(pkg==null||pkg.isEmpty())return null;
  try{
   for(ResolveInfo ri:installedApps()){
    if(!ri.activityInfo.packageName.equals(pkg))continue;
    try{Drawable d=ri.activityInfo.loadBanner(getPackageManager());if(d!=null)return d;}catch(Exception e){}
    break;
   }
   ApplicationInfo ai=getPackageManager().getApplicationInfo(pkg,0);
   if(ai.banner!=0)return getPackageManager().getDrawable(pkg,ai.banner,ai);
  }catch(Exception e){}
  return null;
 }
 String normApp(String x){return x.toLowerCase(Locale.ROOT).replaceAll("[^a-z0-9α-ω]","");}
 ResolveInfo findInstalledFor(String label){
  String[] keys;
  if(label.equals("ERTFLIX"))keys=new String[]{"ertflix","ερτφλιξ"};
  else if(label.equals("Magenta TV"))keys=new String[]{"magenta","magentatv"};
  else if(label.equals("COSMOTE TV"))keys=new String[]{"cosmotetv","cosmote"};
  else if(label.equals("EON / Nova"))keys=new String[]{"eon","nova","eonnova"};
  else if(label.equals("NETFLIX"))keys=new String[]{"netflix"};
  else if(label.equals("Disney+"))keys=new String[]{"disney"};
  else if(label.equals("HBO max"))keys=new String[]{"hbomax","max","hbo"};
  else if(label.equals("prime video"))keys=new String[]{"primevideo","amazonprime","prime"};
  else if(label.equals("YouTube"))keys=new String[]{"youtube"};
  else keys=new String[]{normApp(label)};
  for(ResolveInfo ri:installedApps()){
   String n=normApp(ri.loadLabel(getPackageManager()).toString());
   String pk=normApp(ri.activityInfo.packageName);
   for(String k:keys){
   if(k.length()<=3){if(n.equals(k)||pk.contains("."+k+".")||pk.endsWith("."+k))return ri;}
   else if(n.equals(k)||n.contains(k)||pk.contains(k))return ri;
  }
  }
  return null;
 }
 Drawable realIcon(ResolveInfo ri){
  if(ri==null)return null;
  try{Drawable d=ri.loadIcon(getPackageManager());if(d!=null)return d;}catch(Exception e){}
  try{return getPackageManager().getApplicationIcon(ri.activityInfo.packageName);}catch(Exception e){return null;}
 }
 int lighten(int c,int a){return Color.rgb(Math.min(255,Color.red(c)+a),Math.min(255,Color.green(c)+a),Math.min(255,Color.blue(c)+a));}
 int darken(int c,int a){return Color.rgb(Math.max(0,Color.red(c)-a),Math.max(0,Color.green(c)-a),Math.max(0,Color.blue(c)-a));}
 String noteText(){String n=sp.getString("note","");return n.isEmpty()?"Πατήστε για σημείωση, λίστα ή υπενθύμιση…":n;}
 // v7.61 offline nameday (major fixed feasts, no key/source
 // dependency). Movable Easter feasts are not listed.
 String namedayFor(int month,int day){
  String k=month+"-"+day;
  java.util.HashMap<String,String> m=new java.util.HashMap<>();
  m.put("1-1","Βασίλης, Βασιλική");m.put("1-6","Φώτης, Φωτεινή, Θεοφάνης");m.put("1-7","Γιάννης, Ιωάννης, Ιωάννα");m.put("1-17","Αντώνης, Αντωνία");m.put("1-18","Αθανάσιος, Αθανασία");m.put("1-20","Ευθύμιος");m.put("1-25","Γρηγόρης");m.put("1-30","Τρεις Ιεράρχες");
  m.put("2-2","Υπαπαντή");m.put("2-10","Χαράλαμπος");m.put("2-17","Θεόδωρος, Θεοδώρα");
  m.put("3-9","Σαράντα Μάρτυρες");m.put("3-17","Αλέξης, Αλεξία");m.put("3-25","Ευάγγελος, Ευαγγελία");
  m.put("4-23","Γιώργος, Γεωργία");m.put("4-25","Μάρκος");
  m.put("5-2","Αθανάσιος");m.put("5-5","Ειρήνη");m.put("5-8","Γιάννης, Ιωάννης");m.put("5-21","Κωνσταντίνος, Ελένη");
  m.put("6-11","Βαρθολομαίος");m.put("6-24","Γιάννης, Ιωάννης");m.put("6-29","Πέτρος, Παύλος");m.put("6-30","Απόστολος");
  m.put("7-7","Κυριακή");m.put("7-17","Μαρίνα");m.put("7-20","Ηλίας");m.put("7-22","Μαρία Μαγδαληνή");m.put("7-26","Παρασκευή");m.put("7-27","Παντελής");
  m.put("8-6","Σωτήρης, Σωτηρία");m.put("8-15","Μαρία, Παναγιώτης, Δέσποινα");m.put("8-29","Γιάννης, Ιωάννης");m.put("8-30","Αλέξανδρος");
  m.put("9-1","Συμεών");m.put("9-8","Μαρία");m.put("9-14","Σταύρος, Σταυρούλα");m.put("9-17","Σοφία, Πίστη, Ελπίδα, Αγάπη");m.put("9-20","Ευστάθιος");m.put("9-23","Ξανθίππη");m.put("9-26","Γιάννης, Ιωάννης");
  m.put("10-3","Διονύσης");m.put("10-18","Λουκάς");m.put("10-20","Γεράσιμος");m.put("10-23","Ιάκωβος");m.put("10-26","Δημήτρης, Δημητρία");
  m.put("11-1","Κοσμάς, Δαμιανός");m.put("11-8","Μιχάλης, Άγγελος, Γαβριήλ");m.put("11-9","Νεκτάριος");m.put("11-11","Μηνάς");m.put("11-13","Χρυσόστομος");m.put("11-14","Φίλιππος");m.put("11-16","Ματθαίος");m.put("11-21","Μαρία");m.put("11-25","Αικατερίνη");m.put("11-26","Στυλιανός");m.put("11-30","Ανδρέας");
  m.put("12-4","Βαρβάρα");m.put("12-5","Σάββας");m.put("12-6","Νίκος, Νικολέτα");m.put("12-9","Άννα");m.put("12-12","Σπύρος, Σπυριδούλα");m.put("12-13","Ευστράτιος");m.put("12-15","Ελευθέριος, Ελευθερία");m.put("12-17","Διονύσης");m.put("12-22","Αναστασία, Τασία");m.put("12-24","Ευγενία");m.put("12-25","Χρήστος, Χριστίνα, Χριστούγεννα");m.put("12-26","Εμμανουήλ");m.put("12-27","Στέφανος");
  String v=m.get(k);return v==null?"":v;
 }
 String namedayBody(){
  Calendar c=Calendar.getInstance(TimeZone.getTimeZone("Europe/Athens"));
  String t=namedayFor(c.get(Calendar.MONTH)+1,c.get(Calendar.DAY_OF_MONTH));
  c.add(Calendar.DAY_OF_YEAR,1);
  String tm=namedayFor(c.get(Calendar.MONTH)+1,c.get(Calendar.DAY_OF_MONTH));
  return "Σήμερα: "+(t.isEmpty()?"—":t)+"\nΑύριο: "+(tm.isEmpty()?"—":tm);
 }
 String namedayDetail(){
  StringBuilder sb=new StringBuilder();
  Calendar c=Calendar.getInstance(TimeZone.getTimeZone("Europe/Athens"));
  SimpleDateFormat df=new SimpleDateFormat("EEEE d MMMM",new Locale("el","GR"));
  df.setTimeZone(TimeZone.getTimeZone("Europe/Athens"));
  for(int i=0;i<7;i++){
   String v=namedayFor(c.get(Calendar.MONTH)+1,c.get(Calendar.DAY_OF_MONTH));
   sb.append(i==0?"Σήμερα":i==1?"Αύριο":df.format(c.getTime()))
     .append(": ").append(v.isEmpty()?"—":v).append("\n");
   c.add(Calendar.DAY_OF_YEAR,1);
  }
  sb.append("\nΚύριες σταθερές γιορτές. Οι κινητές γιορτές του Πάσχα δεν περιλαμβάνονται.");
  return sb.toString();
 }
 interface Pick{void onPick(int w);}
 Dialog glassDialog(){
  Dialog d=new Dialog(this);d.requestWindowFeature(Window.FEATURE_NO_TITLE);
  if(d.getWindow()!=null){d.getWindow().setBackgroundDrawable(new ColorDrawable(Color.TRANSPARENT));
   d.getWindow().setDimAmount(0.58f);d.getWindow().addFlags(WindowManager.LayoutParams.FLAG_DIM_BEHIND);}
  // v7.26: keys inside panels count as activity for the saver
  d.setOnKeyListener((dlg,code,ev)->{
   if(ev.getAction()==KeyEvent.ACTION_DOWN)pokeSaver();
   return false;});
  return d;
 }
 LinearLayout panelRoot(String title,String subtitle){
  LinearLayout root=new LinearLayout(this);root.setOrientation(LinearLayout.VERTICAL);root.setPadding(48,40,48,36);root.setBackground(panelGlass());root.setElevation(30f);
  LinearLayout head=row();View accent=new View(this);accent.setBackground(grad(new int[]{lighten(accent(),38),darken(accent(),28)},8));
  LinearLayout.LayoutParams ap=new LinearLayout.LayoutParams(6,54);ap.setMargins(0,2,22,0);head.addView(accent,ap);
  TextView t=tv(title,32,true,panelFg());t.setPadding(0,4,0,4);t.setTypeface(Typeface.create("sans-serif-medium",Typeface.NORMAL));head.addView(t);root.addView(head);
  if(subtitle!=null&&!subtitle.isEmpty()){TextView st=tv(subtitle,15,false,panelMuted());st.setLetterSpacing(0.08f);st.setPadding(0,2,0,2);
   LinearLayout.LayoutParams sp2=new LinearLayout.LayoutParams(-1,-2);sp2.setMargins(0,8,0,0);root.addView(st,sp2);}
  View rule=new View(this);rule.setBackgroundColor(dark?Color.argb(58,255,255,255):Color.argb(60,20,60,110));
  LinearLayout.LayoutParams rp=new LinearLayout.LayoutParams(-1,1);rp.setMargins(0,24,0,8);root.addView(rule,rp);
  addPinnedBar(root); // v7.28 pinned player, above the scrolling list
  return root;
 }
 // v7.6 compact panel: no big title/explanation headers (user
 // photo 16/12: menus ate the space, first movie half-visible)
 LinearLayout panelRootCompact(){
  LinearLayout root=new LinearLayout(this);root.setOrientation(LinearLayout.VERTICAL);
  root.setPadding(dp(22),dp(14),dp(22),dp(12));root.setBackground(panelGlass());root.setElevation(30f);
  addPinnedBar(root); // v7.28 pinned player, above the scrolling list
  return root;
 }
 // v7.15 (user): tidier/compact panel header for Spaces/
 // Podcast - smaller title, short subtitle, less padding,
 // so the list gets the space («το πάνω μέρος πιο
 // συμμαζεμένο»)
 LinearLayout panelRootMm(String title,String subtitle){
  LinearLayout root=new LinearLayout(this);root.setOrientation(LinearLayout.VERTICAL);
  root.setPadding(dp(26),dp(16),dp(26),dp(12));
  root.setBackground(panelGlass());root.setElevation(30f);
  LinearLayout head=row();head.setGravity(Gravity.CENTER_VERTICAL);
  View accent=new View(this);
  accent.setBackground(grad(new int[]{lighten(accent(),38),darken(accent(),28)},8));
  LinearLayout.LayoutParams ap=new LinearLayout.LayoutParams(dp(5),dp(34));
  ap.setMargins(0,0,dp(14),0);head.addView(accent,ap);
  TextView t=tv(title,24,true,panelFg());
  t.setTypeface(Typeface.create("sans-serif-medium",Typeface.NORMAL));
  head.addView(t);root.addView(head);
  if(subtitle!=null&&!subtitle.isEmpty()){
   TextView st=tv(subtitle,13,false,panelMuted());
   st.setLetterSpacing(0.05f);st.setPadding(dp(19),dp(2),0,0);
   st.setSingleLine(true);st.setEllipsize(TextUtils.TruncateAt.END);
   root.addView(st);}
  View rule=new View(this);
  rule.setBackgroundColor(dark?Color.argb(58,255,255,255):Color.argb(60,20,60,110));
  LinearLayout.LayoutParams rp=new LinearLayout.LayoutParams(-1,1);
  rp.setMargins(0,dp(10),0,dp(4));root.addView(rule,rp);
  return root;
 }
 // v7.67 (user 24/12): an opened addon takes the WHOLE screen,
 // tidy, no overlap with the home bars; Back closes it and
 // returns home. Same for every big addon window.
 void showPanelFull(Dialog d,LinearLayout root){
  if(!"keepBg".equals(root.getTag()))root.setBackground(panelGlassFull());
  root.setElevation(0f);
  d.setContentView(root,new ViewGroup.LayoutParams(-1,-1));
  d.show();
  if(d.getWindow()!=null){d.getWindow().setLayout(-1,-1);
   d.getWindow().setGravity(Gravity.CENTER);
   d.getWindow().setDimAmount(0f);}
  root.setAlpha(0f);
  root.animate().alpha(1f).setDuration(220)
   .setInterpolator(new DecelerateInterpolator()).start();
 }
 void showPanelBig(Dialog d,LinearLayout root){showPanelFull(d,root);}
 void showPanel(Dialog d,LinearLayout root){
  int sw=getResources().getDisplayMetrics().widthPixels;int sh=getResources().getDisplayMetrics().heightPixels;
  // v7.64: addon panel on the RIGHT, big left panel stays visible
  d.setContentView(root,new ViewGroup.LayoutParams((int)(sw*0.52),(int)(sh*0.88)));
  d.show();
  if(d.getWindow()!=null){d.getWindow().setLayout((int)(sw*0.52),(int)(sh*0.88));
   d.getWindow().setGravity(Gravity.RIGHT|Gravity.CENTER_VERTICAL);}
  root.setAlpha(0f);root.setScaleX(0.965f);root.setScaleY(0.965f);
  root.animate().alpha(1f).scaleX(1f).scaleY(1f).setDuration(260).setInterpolator(new DecelerateInterpolator()).start();
 }
 Button panelButton(String label,View.OnClickListener cb){
  Button b=new Button(this);b.setText(label);b.setTextSize(18);b.setAllCaps(false);
  b.setTypeface(Typeface.create("sans-serif-medium",Typeface.NORMAL));b.setTextColor(panelFg());b.setPadding(30,14,30,14);b.setIncludeFontPadding(true);b.setLineSpacing(2f,1.12f);
  Runnable bg=()->{GradientDrawable g=dark?grad(new int[]{b.isFocused()?alpha(darken(accent(),22),215):Color.argb(120,52,84,140),b.isFocused()?alpha(darken(accent(),66),205):Color.argb(105,24,48,92)},24):grad(new int[]{Color.argb(235,255,255,255),Color.argb(220,224,238,255)},24);
   g.setStroke(b.isFocused()?3:1,b.isFocused()?Color.WHITE:Color.argb(95,255,255,255));b.setBackground(g);};
  bg.run();b.setOnClickListener(cb);focusFx(b,bg,1.03f);return b;
 }
 LinearLayout panelFooter(Dialog d,Button extra){
  LinearLayout f=row();f.setGravity(Gravity.RIGHT);
  LinearLayout.LayoutParams fp=new LinearLayout.LayoutParams(-1,-2);fp.setMargins(0,24,0,0);f.setLayoutParams(fp);
  if(extra!=null){LinearLayout.LayoutParams ep=new LinearLayout.LayoutParams(-2,66);ep.setMargins(0,0,16,0);f.addView(extra,ep);}
  Button close=panelButton("Κλείσιμο",v->d.dismiss());f.addView(close,new LinearLayout.LayoutParams(-2,66));
  close.postDelayed(()->close.requestFocus(),80);
  return f;
 }


 // v7.42 (user 20/12): «Κάνεις update μπορεί να σου βγάζει
 // μήνυμα με τις βασικές αλλαγές ή προσθήκες» - changelog
 // panel on first open after a version update, once per
 // version (changelog_seen = versionCode), dark/pretty,
 // OK on Κλείσιμο or Back closes it.
 void maybeChangelog(){
  // v7.62: cumulative - all changes from the version the user
  // had (changelog_seen = old versionCode) up to this one,
  // epigrammatic, scrollable. History kept per versionCode
  // (7.x code = x+52) from v7.50 and earlier summaries, so
  // jumping e.g. v7.50 -> v7.62 shows everything in between.
  final int ver=127;
  final int seen=sp.getInt("changelog_seen",0);
  if(seen>=ver)return;
  new Handler(Looper.getMainLooper()).postDelayed(()->{
   if(isFinishing())return;
   if(sp.getInt("changelog_seen",0)>=ver)return;
   sp.edit().putInt("changelog_seen",ver).apply();
   Dialog d=glassDialog();
   LinearLayout root=panelRoot("✨ Τι νέο — v7.75",
    seen>0?"ΟΛΕΣ ΟΙ ΑΛΛΑΓΕΣ ΑΠΟ ΤΗΝ ΕΚΔΟΣΗ ΣΑΣ ΜΕΧΡΙ ΤΩΡΑ":"ΒΑΣΙΚΕΣ ΑΛΛΑΓΕΣ ΚΑΙ ΠΡΟΣΘΗΚΕΣ");
   // {versionCode, icon, text} newest first
   Object[][] hist={
    {127,"📺","Πρόγραμμα TV: μόνο κανάλια που μπορείτε να δείτε — διαλέγετε πάροχο Magenta, Nova, και τους δύο ή κανέναν από Ρυθμίσεις → Πρόγραμμα TV & αθλητικά· ΕΡΤ και Digea φαίνονται πάντα, κανάλια άλλων παρόχων και ξένα κρύβονται"},
    {127,"👁","Πρόγραμμα TV: ήπια επισήμανση επιλογής, χωρίς έντονο κίτρινο γέμισμα που χτυπάει στα μάτια"},
    {126,"📺","Πρόγραμμα TV: οι κατηγορίες φαίνονται πλέον πάνω με λέξεις, χωρίς εικονίδια — Όλες, Αθλητικά, Ταινίες, Ειδήσεις, Παιδικά, Σειρές, Ψυχαγωγία· πατώντας μία φιλτράρονται κανάλια και εκπομπές, από κάτω μένουν ημέρα και ομάδες καναλιών"},
    {125,"⚙","Το κουμπί ρυθμίσεων μένει πάνω δεξιά όπως πριν και το ρολόι πήγε αριστερότερα, για να μην πέφτουν το ένα πάνω στο άλλο· η πάνω μπάρα είναι καθαρή, χωρίς επικάλυψη ώρας, καιρού και εικονιδίων"},
    {124,"⚙","Πάνω μπάρα καθαρή, χωρίς επικάλυψη ώρας, καιρού, εικονιδίων και κουμπιού ρυθμίσεων"},
    {123,"📺","Σήματα καναλιών: μόνο το κανάλι, ολόκληρο και καθαρό σε μία γραμμή, π.χ. Magenta Sport 1, Novasports 1 — χωρίς πάροχο από πάνω και χωρίς κόψιμο"},
    {122,"📺","Σήματα καναλιών ολόκληρα, π.χ. Magenta Sport 1, Novasports 1 — χωρίς κόψιμο"},
    {121,"📺","Πρόγραμμα TV: κατηγορίες χωριστά — Αθλητικά, Ταινίες, Ειδήσεις, Παιδικά και άλλες, με αριθμό εκπομπών· διαλέγοντας κατηγορία μένουν μόνο τα κανάλια που την έχουν εκείνη την ημέρα"},
    {121,"📻","Ράδιο: το Iraklio Web Radio δεν είναι καρφωμένο, βρίσκεται μετά τη μέση της λίστας· οι αγαπημένοι μένουν πρώτοι"},
    {120,"📻","Ράδιο, Spaces και Podcast παίζουν μέχρι να τα σταματήσετε ή να ανοίξει άλλη εφαρμογή με ήχο — τότε σταματούν μόνα τους, ποτέ δύο ήχοι μαζί"},
    {119,"⛶","Όταν ανοίγει πρόσθετο πιάνει όλη την οθόνη συμμαζεμένο, χωρίς να πέφτει στις μπάρες· κατηγορίες χωράνε, Πίσω επιστροφή στην αρχική"},
    {119,"📻","Ράδιο, καιρός, ειδήσεις, μεταδόσεις, βιβλιοθήκη, Πρόγραμμα TV, Spaces, Podcast και Ρυθμίσεις ανοίγουν πλέον σε όλη την οθόνη"},
    {118,"📺","Μεταδόσεις: καθαρά σήματα καναλιών χωρίς σκουπίδια, μικρότερα logo, ομάδες σταθερές χωρίς κύλιση και χωρίς κόψιμο"},
   {118,"🏠","Αρχική χωρίς επικάλυψη: μεταδόσεις τελειώνουν πριν τα πρόσθετα, πρόσθετα ακριβώς πάνω από τις εφαρμογές με λίγο κενό"},
   {118,"📻","Ράδιο: ο τίτλος τραγουδιού φαίνεται ολόκληρος σε δύο γραμμές"},
   {118,"●","Live σκορ από όλες τις μεταδόσεις, χωρίς φίλτρο ομάδας"},
    {117,"🧭","Πλοήγηση: από μεταδόσεις δεξιά στο ράδιο και κάτω στα πρόσθετα· από ράδιο αριστερά μεταδόσεις, πάνω ρυθμίσεις, κάτω πρόσθετα"},
   {117,"📻","Ράδιο: ορατό κουμπί «Όλες οι επιλογές» στο μικρό παράθυρο, OK ανοίγει μεγάλο ράδιο"},
   {117,"⚙","Ρυθμίσεις: πρώτη επιλογή «Επιστροφή»· σήματα καναλιών ανοιχτά ή σκοτεινά από Εμφάνιση"},
   {117,"📺","Μεταδόσεις καθαρότερες: ήπιο φόντο χωρίς έντονο πράσινο, ομάδες και ονόματα προσθέτων χωρίς κόψιμο"},
   {116,"🏠","Νέα αρχική: μεγάλο παράθυρο αριστερά και μικρό δεξιά, από προεπιλογή μεταδόσεις και ράδιο, με επιλογή άλλου πρόσθετου από Ρυθμίσεις"},
    {116,"📺","Μεταδόσεις μεγαλύτερες με καθαρά σήματα καναλιών, ώρα, ομάδες και live σκορ· κάτω πρόσθετα και εφαρμογές ξεχωριστά, φόντο ορατό"},
    {115,"📺","Μεταδόσεις: εφεδρική διαδρομή αν η πηγή δεν απαντήσει και τελευταία καλή λίστα που δεν σβήνεται — το πάνελ δεν μένει κενό"},
    {114,"✨","«Τι νέο» αθροιστικό: βλέπετε επιγραμματικά όλες τις αλλαγές από την έκδοση που είχατε μέχρι τη νέα"},
    {114,"📖","Οδηγός χρήσης για κινητό: Ρυθμίσεις → Σύστημα & ενημέρωση → «Οδηγός χρήσης» με QR — ρυθμίσεις και τι κάνει κάθε πρόσθετο"},
    {114,"📺","Μεταδόσεις: διόρθωση κενού πάνελ — δείχνει τους επόμενους αγώνες και τις επόμενες ημέρες, όχι «Κανένας αγώνας»"},
    {113,"📺","Μεταδόσεις καθαρές: πρώτα σήμα καναλιού, μετά ώρα, μετά ομάδες· η ομάδα σας πρώτη· ζωντανά χρόνος και σκορ με LIVE, τελικό για λίγο"},
    {113,"🎂","Στη θέση των Σημειώσεων μπήκε Εορτολόγιο: σήμερα και αύριο, χωρίς ίντερνετ"},
    {112,"📺","Μεταδόσεις φορτώνουν ξανά κανονικά, με τελευταία καλή λίστα αν η πηγή δεν απαντήσει"},
    {112,"🎨","Θέματα σε ομάδες: Μόνο χρώμα, Μόνο φωτογραφία, Εορταστικά, Ομάδες, Ταπετσαρία από συσκευή — μετά Ανοιχτό ή Σκούρο"},
    {112,"📷","Ταπετσαρία από τη συσκευή σας για φόντο, μένει μέσα στην εφαρμογή, αφαιρείται όποτε θέλετε"},
    {112,"💬","«Πες μας τη γνώμη σου»: εφαρμογή και έκδοση μπαίνουν μόνα τους στο QR, ανώνυμα"},
    {112,"🏟","Στην αγαπημένη ομάδα ρωτάει αν θέλετε και θέμα ομάδας, Ανοιχτό, Σκούρο ή Όχι τώρα"},
    {111,"⚽","Θέματα ομάδων: Παναθηναϊκός, Ολυμπιακός, ΑΕΚ, ΠΑΟΚ, Άρης, Ηρακλής, κανονικά και σκοτεινά"},
    {111,"🏟","Αγαπημένη ομάδα: αθλητικές ειδήσεις πρώτα η ομάδα σας· θέμα ομάδας μόνο όταν το πατήσετε"},
    {110,"💬","«Πες μας τη γνώμη σου» ανώνυμα από κινητό με QR, για λάθη και ιδέες"},
    {109,"🎆","Εορταστικά θέματα Χριστούγεννα και Πρωτοχρονιά 2027, ανοιχτά και σκοτεινά, με σύντομο ήχο επιλογής"},
    {108,"⚙","Ρυθμίσεις σε ενότητες: Εμφάνιση, Αρχική & μπάρα, Πρόγραμμα TV & αθλητικά, Ράδιο & βιβλιοθήκη, Ρύθμιση Muse, Λογαριασμοί, Σύστημα"},
    {108,"✏","Ρύθμιση Muse: όνομα βοηθού, επανάληψη ειδοποίησης 1/2/5/10 λεπτά, ειδοποίηση στο κέντρο κάτω από την μπάρα ώρας"},
    {105,"🔀","Διάταξη αρχικής: ρολόι και ράδιο δεξιά, επόμενες μεταδόσεις αριστερά"},
    {104,"🔔","Ειδοποίηση Muse μικρή και διακριτική, χωρίς ήχο, σβήνει μόνη της, ξαναφαίνεται αν δεν απαντήσετε"},
    {103,"🔔","Ρύθμιση Muse προαιρετική, κλειστή από προεπιλογή, σύνδεση link από κινητό με QR"},
    {102,"📶","Εικονίδιο Wi-Fi πράσινο όταν είναι συνδεδεμένο, ακόμη και με VPN ανοιχτό"},
    {101,"📺","Πρόγραμμα TV: όλα τα κανάλια σε ομάδες Ελεύθερα, Τοπικά, Magenta, Nova, Κύπρος, Ξένα, με τώρα/μετά και υπενθύμιση 2′ πριν"},
    {100,"⬆","Έλεγχος ενημέρωσης και κάθε 6 ώρες και όταν ξυπνάει η συσκευή"},
    {99,"🛡","VPN βρίσκεται και επιλέγεται αυτόματα, εικονίδιο πράσινο/κόκκινο πάνω"},
    {97,"🕐","Μικρά εικονίδια πάνω χωρίς γράμματα, πράσινο ενεργό / κόκκινο ανενεργό, επιλογή από Ρυθμίσεις"},
    {97,"⬆","Ενημέρωση σε κάθε άνοιγμα, απευθείας κατέβασμα μέσα στην εφαρμογή"},
    {94,"📺","Πρόγραμμα TV: φίλτρα Όλα/Ελεύθερα/Magenta/Nova, πλοήγηση βήμα-βήμα, όμορφες λεπτομέρειες εκπομπής"},
    {92,"📺","Πρόγραμμα TV πρόσθετο με κανάλια, πρόγραμμα ημέρας, κατηγορίες και υπενθυμίσεις"},
    {91,"🏟","Επιλογή αγαπημένης ομάδας για σκορ, μεταδόσεις, ειδήσεις και ειδοποιήσεις"},
    {84,"🎬","Βιβλιοθήκη: φίλτρο εποχής με εορταστικούς τίτλους ανά πλατφόρμα"},
    {80,"🎧","Spaces: αυτόματη ανανέωση λίστας, player καρφωμένος να μη χάνεται"},
    {77,"🛰","Δορυφορική εικόνα καιρού και προαιρετική προφύλαξη δορυφόρου"},
    {74,"🎬","Βιβλιοθήκη: μία αφίσα ανά τίτλο, πληροφορίες και άνοιγμα στην εφαρμογή"},
    {67,"🎧","Spaces: αναζήτηση @χρήστη και #θέματος, αγαπημένοι με ειδοποίηση"},
    {63,"🎙","Ελληνικά Spaces και Podcast πρόσθετα, ένας ήχος κάθε φορά"},
    {58,"📻","Ράδιο: ελληνικοί σταθμοί, αγαπημένα, κατηγορίες, τίτλος τραγουδιού"},
    {52,"🏠","Ελληνική αρχική οθόνη με ειδήσεις, καιρό, μεταδόσεις, live σκορ και βιβλιοθήκη"}};
   ScrollView sv=new ScrollView(this);sv.setFillViewport(true);
   LinearLayout list=new LinearLayout(this);list.setOrientation(LinearLayout.VERTICAL);
   // holiday wishes first where they exist in this update span
   java.util.List<String[]> items=new java.util.ArrayList<>();
   items.add(new String[]{"🎄","Καλές γιορτές! Με υγεία, χαμόγελα και όμορφες στιγμές με τους ανθρώπους που αγαπάτε"});
   for(Object[] h:hist){
    int code=(Integer)h[0];
    if(seen>0&&code<=seen)continue;
    items.add(new String[]{(String)h[1],(String)h[2]});
   }
   for(String[] it:items){
    LinearLayout item=row();item.setGravity(Gravity.CENTER_VERTICAL);
    item.setPadding(dp(18),dp(14),dp(18),dp(14));
    GradientDrawable bg=dark?grad(new int[]{Color.argb(120,24,44,82),Color.argb(105,12,26,52)},24)
      :grad(new int[]{Color.argb(235,255,255,255),Color.argb(220,232,242,255)},24);
    bg.setStroke(1,dark?Color.argb(70,190,220,255):Color.argb(100,120,160,210));
    item.setBackground(bg);
    TextView ic=tv(it[0],26,false,panelFg());ic.setGravity(Gravity.CENTER);
    item.addView(ic,new LinearLayout.LayoutParams(dp(54),-2));
    TextView tx=tv(it[1],21,false,panelFg());tx.setLineSpacing(3f,1.18f);
    item.addView(tx,new LinearLayout.LayoutParams(0,-2,1));
    LinearLayout.LayoutParams ip=new LinearLayout.LayoutParams(-1,-2);
    ip.setMargins(0,dp(5),0,dp(5));list.addView(item,ip);
   }
   sv.addView(list);root.addView(sv,new LinearLayout.LayoutParams(-1,0,1));
   root.addView(panelFooter(d,null));
   showPanel(d,root);
  },1200);
 }

 // v7.45: in-app update. Checked on EVERY open/return home
 // (user rule 22-23/12), public GitHub releases/latest API,
 // no key/account, nothing personal sent. If a newer version
 // exists the panel shows on every open until installed;
 // «Λήψη» downloads the release APK asset DIRECTLY inside the
 // app (never a folder/page picker) and hands it to Android,
 // which asks the final install confirmation (no silent
 // install is possible). Silent on any check failure.
 boolean updChecking=false; long updAttemptAt=0;
 // v7.48 (user 23/12 03:01 «Ναι, βάλε περιοδικό έλεγχο»): if
 // the Launcher stays permanently open, «every open» may not
 // run for days. So also check every 6 hours while it stays
 // open, on screen-on/wake, and on return home (onResume).
 // Lightweight check only - nothing downloads until the user
 // taps «Λήψη». Dialog: once per version per session on
 // discovery, reminder once per return home until installed,
 // never over another app; the top-pill update icon persists.
 static final long UPD_PERIOD_MS=6L*60L*60L*1000L;
 final Handler updHandler=new Handler(Looper.getMainLooper());
 String updDialogTag=""; boolean updRemindPending=false;
 BroadcastReceiver wakeReceiver=null;
 final Runnable updTimerRun=new Runnable(){public void run(){
  maybeUpdateCheck();
  updHandler.postDelayed(this,UPD_PERIOD_MS);
 }};
 void startUpdateTimer(){
  updHandler.removeCallbacks(updTimerRun);
  updHandler.postDelayed(updTimerRun,UPD_PERIOD_MS);
 }
 void registerWakeReceiver(){
  if(wakeReceiver!=null)return;
  wakeReceiver=new BroadcastReceiver(){
   public void onReceive(Context c,Intent i){maybeUpdateCheck();}
  };
  IntentFilter f=new IntentFilter(Intent.ACTION_SCREEN_ON);
  f.addAction(Intent.ACTION_USER_PRESENT);
  try{registerReceiver(wakeReceiver,f);}catch(Exception e){wakeReceiver=null;}
 }
 void maybeUpdateCheck(){
  long now=System.currentTimeMillis();
  if(updChecking||now-updAttemptAt<60000)return; // onCreate+onResume guard only
  if(sp.getInt("changelog_seen",0)<120)return; // never stack on «Τι νέο»
  updAttemptAt=now;updChecking=true;
  new Thread(()->{
   try{
    HttpURLConnection c=(HttpURLConnection)new URL(
     "https://api.github.com/repos/0ur910s-wq/greek-tv-launcher/releases/latest").openConnection();
    c.setConnectTimeout(6000);c.setReadTimeout(8000);
    c.setRequestProperty("Accept","application/vnd.github+json");
    c.setRequestProperty("User-Agent","GreekTVLauncher");
    if(c.getResponseCode()!=200)return;
    StringBuilder sb=new StringBuilder();
    BufferedReader br=new BufferedReader(new InputStreamReader(c.getInputStream(),"UTF-8"));
    String l;while((l=br.readLine())!=null)sb.append(l);br.close();
    JSONObject o=new JSONObject(sb.toString());
    if(o.optBoolean("draft",false)||o.optBoolean("prerelease",false))return;
    String tag=o.optString("tag_name",""),apk="";
    JSONArray assets=o.optJSONArray("assets");
    if(assets!=null)for(int i=0;i<assets.length();i++){
     JSONObject a=assets.optJSONObject(i);if(a==null)continue;
     String nm=a.optString("name","").toLowerCase(Locale.US);
     if(nm.endsWith(".apk")){apk=a.optString("browser_download_url","");break;}
    }
    String cur="";
    try{cur=getPackageManager().getPackageInfo(getPackageName(),0).versionName;}catch(Exception e){}
    if(tag.isEmpty()||cur.isEmpty())return;
    boolean newer=verNewer(tag,cur);
    sp.edit().putString("upd_avail_tag",newer?tag:"")
      .putString("upd_avail_apk",newer?apk:"").apply();
    runOnUiThread(()->updateTopBar(new Date()));
    if(!newer||apk.isEmpty())return;
    final String ftag=tag,fcur=cur,fapk=apk;
    runOnUiThread(()->{
     // v7.48: no nagging - dialog on discovery, then only a
     // reminder when returning home; icon stays in the pill.
     if(!homeForeground){updRemindPending=true;return;}
     if(ftag.equals(updDialogTag)&&!updRemindPending)return;
     updDialogTag=ftag;updRemindPending=false;
     showUpdateDialog(ftag,fcur,fapk);
    });
   }catch(Exception e){}finally{updChecking=false;}
  }).start();
 }
 int[] verParts(String s){
  String t=s==null?"":s.trim().toLowerCase(Locale.US);
  if(t.startsWith("tv-"))t=t.substring(3);
  if(t.startsWith("v"))t=t.substring(1);
  List<Integer> out=new ArrayList<>();
  for(String p:t.split("[^0-9]+"))if(!p.isEmpty())try{out.add(Integer.parseInt(p));}catch(Exception e){}
  int[] r=new int[out.size()];for(int i=0;i<r.length;i++)r[i]=out.get(i);return r;
 }
 boolean verNewer(String a,String b){
  int[] x=verParts(a),y=verParts(b);
  for(int i=0;i<Math.max(x.length,y.length);i++){
   int xi=i<x.length?x[i]:0,yi=i<y.length?y[i]:0;
   if(xi!=yi)return xi>yi;
  }
  return false;
 }
 void showUpdateDialog(String tag,String cur,String apkUrl){
  if(isFinishing())return;
  Dialog d=glassDialog();
  LinearLayout root=panelRoot("⬆ Νέα έκδοση "+tag,"ΕΝΗΜΕΡΩΣΗ ΔΙΑΘΕΣΙΜΗ");
  TextView tx=tv("Βγήκε νέα έκδοση του Ελληνικού TV Launcher ("+tag+")."
   +" Εσείς έχετε την v"+cur+".\n\nΠατήστε «Λήψη» και το νέο αρχείο θα κατέβει"
   +" απευθείας εδώ. Μετά το Android θα ζητήσει την τελική επιβεβαίωση"
   +" εγκατάστασης — μπαίνει πάνω από το παλιό, χωρίς απεγκατάσταση,"
   +" για να κρατήσετε τις ρυθμίσεις σας.",20,false,panelFg());
  tx.setLineSpacing(4f,1.2f);
  LinearLayout.LayoutParams tp=new LinearLayout.LayoutParams(-1,-2);
  tp.setMargins(dp(6),dp(14),dp(6),dp(6));root.addView(tx,tp);
  Button dl=panelButton("⬇ Λήψη",v->{d.dismiss();downloadUpdate(apkUrl);});
  root.addView(panelFooter(d,dl));
  showPanel(d,root);
  dl.postDelayed(()->dl.requestFocus(),180);
 }
 void downloadUpdate(String apkUrl){
  Toast.makeText(this,"⬇ Κατεβαίνει η νέα έκδοση…",Toast.LENGTH_LONG).show();
  new Thread(()->{
   try{
    java.io.File dir=getExternalFilesDir(null);
    if(dir==null)dir=getCacheDir();
    java.io.File out=new java.io.File(dir,"greek-tv-launcher-update.apk");
    HttpURLConnection c=(HttpURLConnection)new URL(apkUrl).openConnection();
    c.setConnectTimeout(10000);c.setReadTimeout(60000);
    c.setRequestProperty("User-Agent","GreekTVLauncher");
    c.setInstanceFollowRedirects(true);
    if(c.getResponseCode()!=200)throw new Exception("http "+c.getResponseCode());
    InputStream in=c.getInputStream();
    java.io.FileOutputStream fo=new java.io.FileOutputStream(out);
    byte[] buf=new byte[65536];int r;
    while((r=in.read(buf))>0)fo.write(buf,0,r);
    fo.close();in.close();c.disconnect();
    if(out.length()<100000)throw new Exception("small file");
    runOnUiThread(()->installApk(out));
   }catch(Exception e){
    runOnUiThread(()->Toast.makeText(this,
     "Η λήψη δεν ολοκληρώθηκε. Ελέγξτε το ίντερνετ και ξαναδοκιμάστε.",
     Toast.LENGTH_LONG).show());
   }
  }).start();
 }
 void installApk(java.io.File apk){
  try{
   if(Build.VERSION.SDK_INT>=26&&!getPackageManager().canRequestPackageInstalls()){
    Toast.makeText(this,"Δώστε μία φορά άδεια εγκατάστασης στον Ελληνικό TV Launcher και ξαναπατήστε Λήψη",
     Toast.LENGTH_LONG).show();
    try{startActivity(new Intent(
      android.provider.Settings.ACTION_MANAGE_UNKNOWN_APP_SOURCES,
      Uri.parse("package:"+getPackageName())));}catch(Exception e){}
    return;
   }
   Uri uri;
   if(Build.VERSION.SDK_INT>=24){
    uri=Uri.parse("content://"+getPackageName()+".updateprovider/update.apk");
   }else uri=Uri.fromFile(apk);
   Intent i=new Intent(Intent.ACTION_VIEW);
   i.setDataAndType(uri,"application/vnd.android.package-archive");
   i.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION|Intent.FLAG_ACTIVITY_NEW_TASK);
   startActivity(i);
  }catch(Exception e){
   Toast.makeText(this,"Δεν άνοιξε η εγκατάσταση: "+e.getMessage(),Toast.LENGTH_LONG).show();
  }
 }

 // v4.1: Google News links resolved to publisher URL (no consent page).
 // v4.0: explicit ▲▼ selection for selectable lists (broadcasts,
 // news, live scores). Android focus search left focus on the
 // "Κλείσιμο" button and rows never highlighted/moved on Mi Box,
 // so selection is now tracked directly: highlighted row moves
 // with ▲▼, OK picks it, ▼ past the last row selects Κλείσιμο.
 void attachSelectable(Dialog d,ScrollView sv,List<View> rows,LinearLayout foot,Pick pick){attachSelectableAt(d,sv,rows,foot,0,pick);}
 void attachSelectableAt(Dialog d,ScrollView sv,List<View> rows,LinearLayout foot,int start,Pick pick){
  Button close=null;
  for(int i=0;i<foot.getChildCount();i++)if(foot.getChildAt(i) instanceof Button)close=(Button)foot.getChildAt(i);
  final Button closeBtn=close;
  if(closeBtn!=null)closeBtn.setFocusable(false);
  final int[] sel={Math.max(0,Math.min(start,Math.max(0,rows.size()-1)))};final boolean[] picked={false};
  // v5.9: long-press OK opens Move/Remove/Add while OK is still
  // held; the release (ACTION_UP) then reached this dialog and
  // instantly picked the first row, so the menu closed too fast.
  // Only a FRESH OK press (repeatCount 0) inside the dialog may
  // pick; repeats/releases from the opening long-press are ignored.
  final boolean[] okFreshDown={false};
  Runnable paint=()->{
   for(int i=0;i<rows.size();i++){
    View r=rows.get(i);boolean on=i==sel[0];
    boolean museRow="museRow".equals(r.getTag());
    GradientDrawable g=museRow
     ?grad(on?new int[]{Color.argb(235,18,74,52),Color.argb(235,10,44,34)}
             :new int[]{Color.argb(205,17,28,30),Color.argb(205,11,20,24)},22)
     :on?(dark?grad(new int[]{alpha(darken(accent(),16),230),alpha(darken(accent(),74),220)},24):grad(new int[]{Color.argb(250,255,255,255),Color.argb(240,214,234,255)},24)):grad(new int[]{Color.argb(0,0,0,0),Color.argb(0,0,0,0)},24);
    g.setStroke(museRow?(on?3:1):(on?3:0),
     museRow?(on?Color.argb(235,110,231,183):Color.argb(120,52,211,153)):Color.WHITE);
    r.setBackground(g);
    if(museRow)r.setElevation(on?dp(6):dp(2));
    View tv2=findTaggedIn(r,"mmTitle");
    if(tv2!=null)tv2.setSelected(on);
    r.setScaleX(on?1.015f:1f);r.setScaleY(on?1.015f:1f);
   }
   if(closeBtn!=null){
    boolean on=sel[0]>=rows.size();
    GradientDrawable g=dark?grad(new int[]{on?alpha(darken(accent(),16),230):Color.argb(120,52,84,140),on?Color.argb(220,38,88,170):Color.argb(105,24,48,92)},24):grad(new int[]{Color.argb(235,255,255,255),Color.argb(220,224,238,255)},24);
    g.setStroke(on?3:1,on?Color.WHITE:Color.argb(95,255,255,255));closeBtn.setBackground(g);
   }
   if(sel[0]<rows.size()){
    final View r=rows.get(sel[0]);
    sv.post(()->sv.smoothScrollTo(0,Math.max(0,r.getTop()-dp(10))));
   }
  };
  paint.run();sv.post(paint);
  d.setOnKeyListener((dialog,code,ev)->{
   if(code==KeyEvent.KEYCODE_DPAD_DOWN||code==KeyEvent.KEYCODE_DPAD_UP
      ||code==KeyEvent.KEYCODE_DPAD_LEFT||code==KeyEvent.KEYCODE_DPAD_RIGHT){
    if(ev.getAction()==KeyEvent.ACTION_DOWN){
     if(code==KeyEvent.KEYCODE_DPAD_DOWN)sel[0]=Math.min(rows.size(),sel[0]+1);
     else if(code==KeyEvent.KEYCODE_DPAD_UP)sel[0]=Math.max(0,sel[0]-1);
     paint.run();
    }
    return true;
   }
   if(code==KeyEvent.KEYCODE_DPAD_CENTER||code==KeyEvent.KEYCODE_ENTER||code==KeyEvent.KEYCODE_NUMPAD_ENTER){
    if(ev.getAction()==KeyEvent.ACTION_DOWN&&ev.getRepeatCount()==0)okFreshDown[0]=true;
    if(ev.getAction()==KeyEvent.ACTION_UP&&okFreshDown[0]){
     okFreshDown[0]=false;
     if(sel[0]>=rows.size())d.dismiss();
     else if(!picked[0]){picked[0]=true;pick.onPick(sel[0]);}
    }
    return true;
   }
   if(code==KeyEvent.KEYCODE_BACK){
    if(ev.getAction()==KeyEvent.ACTION_DOWN)d.dismiss();
    return true;
   }
   return false;
  });
 }
 void showText(String title,String body){
  Dialog d=glassDialog();
  String sub=title.equals("Αθλητικές ειδήσεις")?"ΣΗΜΕΡΑ · ΝΕΟΤΕΡΕΣ ΠΡΩΤΑ":title.equals("Ειδήσεις")?"ΕΛΛΑΔΑ · ΤΕΛΕΥΤΑΙΑ ΝΕΑ":title.equals("Καιρός")?"ΤΩΡΑ · ΩΡΕΣ · 7 ΗΜΕΡΕΣ":title.startsWith("Live σκορ")?"ΑΓΩΝΕΣ ΣΗΜΕΡΑ":title.startsWith("Επόμενες αθλητικές")?"ΕΛΛΗΝΙΚΕΣ ΟΜΑΔΕΣ · ΩΡΑ · ΚΑΝΑΛΙ":title.contains("Ημερολόγιο")?"ΕΠΟΜΕΝΕΣ 7 ΗΜΕΡΕΣ":"";
  LinearLayout root=panelRoot(title,sub);
  ScrollView sv=new ScrollView(this);sv.setFillViewport(true);
  LinearLayout list=new LinearLayout(this);list.setOrientation(LinearLayout.VERTICAL);
  String[] lines=(body==null?"":body).split("\n");boolean first=true;
  for(String raw:lines){
   String line=raw.trim();if(line.isEmpty())continue;
   if(line.startsWith("•"))line=line.substring(1).trim();
   LinearLayout item=row();item.setGravity(Gravity.TOP);item.setPadding(4,18,4,18);
   View dot=new View(this);GradientDrawable dd=new GradientDrawable();dd.setShape(GradientDrawable.OVAL);
   dd.setColor(dark?lighten(accent(),28):darken(accent(),30));
   LinearLayout.LayoutParams dp=new LinearLayout.LayoutParams(9,9);dp.setMargins(2,13,20,0);item.addView(dot,dp);dot.setBackground(dd);
   boolean hero=title.equals("Καιρός")&&first;
   TextView x=tv(line,hero?34:21,hero,panelFg());x.setLineSpacing(6f,1.24f);
   if(hero)x.setTypeface(Typeface.create("sans-serif-light",Typeface.NORMAL));
   int dash=line.lastIndexOf(" - ");
   if((title.equals("Ειδήσεις")||title.equals("Αθλητικές ειδήσεις"))&&dash>20){android.text.SpannableString ss=new android.text.SpannableString(line);
    ss.setSpan(new android.text.style.ForegroundColorSpan(panelMuted()),dash,line.length(),33);
    ss.setSpan(new android.text.style.RelativeSizeSpan(0.78f),dash,line.length(),33);x.setText(ss);}
   item.addView(x,new LinearLayout.LayoutParams(0,-2,1));list.addView(item);
   View sep=new View(this);sep.setBackgroundColor(dark?Color.argb(34,255,255,255):Color.argb(38,20,60,110));
   list.addView(sep,new LinearLayout.LayoutParams(-1,1));
   first=false;
  }
  if(list.getChildCount()==0){TextView x=tv("Δεν υπάρχουν στοιχεία τώρα.",21,false,panelMuted());x.setPadding(4,20,4,20);list.addView(x);}
  sv.addView(list);root.addView(sv,new LinearLayout.LayoutParams(-1,0,1));
  Button satBtn=title.equals("Καιρός")?panelButton("🛰 Δορυφόρος",v->{d.dismiss();showSatellite();}):null;
  root.addView(panelFooter(d,satBtn));showPanelFull(d,root);
 }

 // v7.24 (user 17/12): satellite weather, option inside Καιρός
 // (not wallpaper - too much on home screen to see it). EUMETSAT
 // MTG GeoColour: ~10-min cadence, natural colour by day, IR
 // clouds over night lights after dark, so day/night follows the
 // real hour. Greece + nearby countries (Italy/Balkans/Turkey/
 // Cyprus/N.Africa edge). Light: only on open, 6 frames of the
 // last hour at 1024px, decoded once, animation is just swapping
 // bitmaps; nothing runs in background or on home screen.
 String satUrl(long utcMs){
  String base="https://view.eumetsat.int/geoserver/wms?service=WMS&version=1.3.0&request=GetMap"
   +"&layers=backgrounds:ne_gray,mtg_fd:rgb_geocolour,backgrounds:ne_10m_coastline,backgrounds:ne_boundary_lines_land"
   +"&bbox=32,8,48,38&width=1024&height=547&srs=EPSG:4326&styles=&format=image/jpeg&bgcolor=0x000000";
  if(utcMs<=0)return base;
  SimpleDateFormat f=new SimpleDateFormat("yyyy-MM-dd'T'HH:mm:ss'Z'",Locale.US);
  f.setTimeZone(TimeZone.getTimeZone("UTC"));
  return base+"&time="+f.format(new Date(utcMs));
 }
 Bitmap satFetch(long utcMs){
  HttpURLConnection c=null;
  try{
   c=(HttpURLConnection)new URL(satUrl(utcMs)).openConnection();
   c.setConnectTimeout(15000);c.setReadTimeout(25000);
   c.setRequestProperty("User-Agent","GreekTVLauncher/7.27");
   if(c.getResponseCode()!=200)return null;
   String ct=c.getContentType();if(ct!=null&&!ct.startsWith("image/"))return null;
   return BitmapFactory.decodeStream(c.getInputStream());
  }catch(Exception e){return null;}finally{if(c!=null)c.disconnect();}
 }
 void showSatellite(){
  Dialog d=glassDialog();
  LinearLayout root=panelRoot("🛰 Δορυφόρος — Ελλάδα και γύρω",
   "ΣΥΝΝΕΦΑ ΤΕΛΕΥΤΑΙΑΣ ΩΡΑΣ · ΚΙΝΗΣΗ ΜΕ ▶ · ΜΕΡΑ ΦΥΣΙΚΑ ΧΡΩΜΑΤΑ, ΝΥΧΤΑ ΥΠΕΡΥΘΡΗ ΕΙΚΟΝΑ");
  final ImageView img=new ImageView(this);
  img.setScaleType(ImageView.ScaleType.FIT_CENTER);
  img.setBackgroundColor(Color.rgb(4,10,20));
  root.addView(img,new LinearLayout.LayoutParams(-1,0,1));
  final TextView cap=tv("⏳ Φόρτωση δορυφορικής εικόνας…",17,false,panelMuted());
  cap.setPadding(4,14,4,0);root.addView(cap);
  final List<Bitmap> frames=new ArrayList<>();
  final List<String> labels=new ArrayList<>();
  final int[] idx={0};final boolean[] playing={true};final boolean[] alive={true};
  final Handler h=new Handler(Looper.getMainLooper());
  final Button playBtn=panelButton("⏸ Παύση",null);
  final Runnable[] anim=new Runnable[1];
  anim[0]=()->{
   if(!alive[0]||frames.size()<2)return;
   idx[0]=(idx[0]+1)%frames.size();
   img.setImageBitmap(frames.get(idx[0]));
   cap.setText(labels.get(idx[0])+"  ·  καρέ "+(idx[0]+1)+"/"+frames.size()
    +"  ·  Πηγή: EUMETSAT / NASA");
   h.postDelayed(anim[0],idx[0]==frames.size()-1?1600:750);
  };
  playBtn.setOnClickListener(v->{
   playing[0]=!playing[0];
   playBtn.setText(playing[0]?"⏸ Παύση":"▶ Κίνηση σύννεφων");
   h.removeCallbacks(anim[0]);
   if(playing[0]&&frames.size()>1)h.postDelayed(anim[0],400);
  });
  Button reloadBtn=panelButton("↻ Ανανέωση",v->{d.dismiss();showSatellite();});
  LinearLayout foot=row();foot.setGravity(Gravity.RIGHT);
  LinearLayout.LayoutParams fp=new LinearLayout.LayoutParams(-1,-2);fp.setMargins(0,18,0,0);foot.setLayoutParams(fp);
  foot.addView(reloadBtn,new LinearLayout.LayoutParams(-2,66));
  LinearLayout.LayoutParams pp=new LinearLayout.LayoutParams(-2,66);pp.setMargins(16,0,16,0);
  foot.addView(playBtn,pp);
  Button close=panelButton("Κλείσιμο",v->d.dismiss());
  foot.addView(close,new LinearLayout.LayoutParams(-2,66));
  root.addView(foot);
  d.setOnDismissListener(x->{alive[0]=false;h.removeCallbacks(anim[0]);});
  showPanelBig(d,root);
  playBtn.postDelayed(()->playBtn.requestFocus(),120);
  new Thread(()->{
   // newest first so something shows fast, then older frames;
   // latest frame = no TIME (always newest available), older
   // frames stepped back 10 min from ~20 min ago (publish lag).
   long base=(System.currentTimeMillis()-20*60000L)/600000L*600000L;
   long[] times={0,base-10*60000L,base-20*60000L,base-30*60000L,base-40*60000L,base-50*60000L};
   SimpleDateFormat lf=new SimpleDateFormat("HH:mm",Locale.getDefault());
   for(int i=0;i<times.length;i++){
    if(!alive[0])return;
    Bitmap b=satFetch(times[i]);
    if(b==null)continue;
    final Bitmap fb=b;
    final String lab=i==0?"Τελευταία δορυφορική εικόνα (περίπου live)"
      :"Δορυφορική εικόνα "+lf.format(new Date(times[i]))+" ώρα Ελλάδας";
    runOnUiThread(()->{
     if(!alive[0])return;
     frames.add(0,fb);labels.add(0,lab);
     idx[0]=frames.size()-1;
     img.setImageBitmap(fb);
     cap.setText(lab+"  ·  φόρτωση καρέ "+frames.size()+"/6…  ·  Πηγή: EUMETSAT / NASA");
    });
   }
   runOnUiThread(()->{
    if(!alive[0])return;
    if(frames.isEmpty()){
     cap.setText("⚠ Δεν φορτώθηκε δορυφορική εικόνα — ελέγξτε σύνδεση και πατήστε ↻ Ανανέωση.");
     playBtn.setText("▶ Κίνηση σύννεφων");playing[0]=false;return;
    }
    idx[0]=frames.size()-1;
    img.setImageBitmap(frames.get(idx[0]));
    cap.setText(labels.get(idx[0])+"  ·  "+frames.size()+" καρέ τελευταίας ώρας  ·  Πηγή: EUMETSAT / NASA");
    if(playing[0]&&frames.size()>1)h.postDelayed(anim[0],1400);
   });
  }).start();
 }

 // v3.6: headlines are selectable; OK opens the article in a
 // embedded WebView browser inside the launcher, with a back button.
 void showNews(String title,List<NewsItem> items,String fallback){
  if(items==null||items.isEmpty()){showText(title,fallback);return;}
  Dialog d=glassDialog();
  String sub=title.equals("Αθλητικές ειδήσεις")?"ΣΗΜΕΡΑ · ΝΕΟΤΕΡΕΣ ΠΡΩΤΑ · ▲▼ ΕΠΙΛΟΓΗ · OK ΑΝΟΙΓΜΑ":"ΕΛΛΑΔΑ · ΤΕΛΕΥΤΑΙΑ ΝΕΑ · ▲▼ ΕΠΙΛΟΓΗ · OK ΑΝΟΙΓΜΑ";
  LinearLayout root=panelRoot(title,sub);
  ScrollView sv=new ScrollView(this);sv.setFillViewport(true);
  LinearLayout list=new LinearLayout(this);list.setOrientation(LinearLayout.VERTICAL);list.setPadding(2,8,2,8);
  SimpleDateFormat tf=new SimpleDateFormat("HH:mm",new Locale("el","GR"));
  tf.setTimeZone(TimeZone.getTimeZone("Europe/Athens"));
  boolean sport=title.equals("Αθλητικές ειδήσεις");
  List<View> selRows=new ArrayList<>();
  for(NewsItem n:items){
   final NewsItem item=n;
   LinearLayout rowItem=row();rowItem.setGravity(Gravity.CENTER_VERTICAL);rowItem.setPadding(22,16,22,16);
   View dot=new View(this);GradientDrawable dd=new GradientDrawable();dd.setShape(GradientDrawable.OVAL);
   dd.setColor(sport?Color.rgb(52,211,153):lighten(accent(),28));
   LinearLayout.LayoutParams dp2=new LinearLayout.LayoutParams(9,9);dp2.setMargins(2,0,20,0);rowItem.addView(dot,dp2);dot.setBackground(dd);
   String line=(sport&&item.when>0?tf.format(new Date(item.when))+"  ":"")+item.title;
   TextView x=tv(line,21,false,panelFg());x.setLineSpacing(5f,1.22f);x.setMaxLines(2);
   x.setEllipsize(android.text.TextUtils.TruncateAt.END);
   int dash=line.lastIndexOf(" - ");
   if(dash>20){android.text.SpannableString ss=new android.text.SpannableString(line);
    ss.setSpan(new android.text.style.ForegroundColorSpan(panelMuted()),dash,line.length(),33);
    ss.setSpan(new android.text.style.RelativeSizeSpan(0.78f),dash,line.length(),33);x.setText(ss);}
   rowItem.addView(x,new LinearLayout.LayoutParams(0,-2,1));
   TextView chev=tv("›",24,false,panelMuted());chev.setPadding(14,0,2,0);rowItem.addView(chev);
   Runnable bg=()->{GradientDrawable g=rowItem.isFocused()?(dark?grad(new int[]{alpha(darken(accent(),26),215),alpha(darken(accent(),74),200)},24):grad(new int[]{Color.argb(245,255,255,255),Color.argb(235,222,238,255)},24)):grad(new int[]{Color.argb(0,0,0,0),Color.argb(0,0,0,0)},24);
    g.setStroke(rowItem.isFocused()?2:0,Color.argb(225,255,255,255));rowItem.setBackground(g);};
   bg.run();
   rowItem.setFocusable(false);rowItem.setFocusableInTouchMode(false);
   rowItem.setOnFocusChangeListener((view,f)->{bg.run();
    view.animate().scaleX(f?1.012f:1f).scaleY(f?1.012f:1f).setDuration(180).start();
    if(f)view.post(()->{android.graphics.Rect r=new android.graphics.Rect(0,0,view.getWidth(),view.getHeight());view.requestRectangleOnScreen(r,false);});});
   rowItem.setOnClickListener(v->openArticle(item));
   LinearLayout.LayoutParams rp2=new LinearLayout.LayoutParams(-1,-2);rp2.setMargins(0,3,0,3);list.addView(rowItem,rp2);
   View sep=new View(this);sep.setBackgroundColor(dark?Color.argb(34,255,255,255):Color.argb(38,20,60,110));
   list.addView(sep,new LinearLayout.LayoutParams(-1,1));
   selRows.add(rowItem);
  }
  sv.addView(list);root.addView(sv,new LinearLayout.LayoutParams(-1,0,1));
  LinearLayout foot=panelFooter(d,null);root.addView(foot);showPanelFull(d,root);
  attachSelectable(d,sv,selRows,foot,idx->openArticle(items.get(idx)));
 }
 // v3.7: live-score rows are selectable; OK opens embedded details
 // (score/status/competition/time) and, when the source gives a
 // link, the match page in the embedded browser.
 void showScores(){
  String title="Live σκορ — όλες οι μεταδόσεις";
  if(scoreList==null||scoreList.isEmpty()){showText(title,bcPlain(fullScores));return;}
  Dialog d=glassDialog();
  LinearLayout root=panelRoot(title,"ΑΓΩΝΕΣ ΣΗΜΕΡΑ · ▲▼ ΕΠΙΛΟΓΗ · OK ΛΕΠΤΟΜΕΡΕΙΕΣ");
  ScrollView sv=new ScrollView(this);sv.setFillViewport(true);
  LinearLayout list=new LinearLayout(this);list.setOrientation(LinearLayout.VERTICAL);list.setPadding(2,8,2,8);
  List<View> selRows=new ArrayList<>();
  for(NewsItem n:scoreList){
   final NewsItem item=n;
   LinearLayout rowItem=row();rowItem.setGravity(Gravity.CENTER_VERTICAL);rowItem.setPadding(22,16,22,16);
   View dot=new View(this);GradientDrawable dd=new GradientDrawable();dd.setShape(GradientDrawable.OVAL);
   dd.setColor(Color.rgb(52,211,153));
   LinearLayout.LayoutParams dp2=new LinearLayout.LayoutParams(9,9);dp2.setMargins(2,0,20,0);rowItem.addView(dot,dp2);dot.setBackground(dd);
   TextView x=tv("",21,false,panelFg());x.setText(bcColored(item.title));x.setLineSpacing(5f,1.22f);x.setMaxLines(2);
   x.setEllipsize(android.text.TextUtils.TruncateAt.END);
   rowItem.addView(x,new LinearLayout.LayoutParams(0,-2,1));
   TextView chev=tv("›",24,false,panelMuted());chev.setPadding(14,0,2,0);rowItem.addView(chev);
   Runnable bg=()->{GradientDrawable g=rowItem.isFocused()?(dark?grad(new int[]{alpha(darken(accent(),26),215),alpha(darken(accent(),74),200)},24):grad(new int[]{Color.argb(245,255,255,255),Color.argb(235,222,238,255)},24)):grad(new int[]{Color.argb(0,0,0,0),Color.argb(0,0,0,0)},24);
    g.setStroke(rowItem.isFocused()?2:0,Color.argb(225,255,255,255));rowItem.setBackground(g);};
   bg.run();
   rowItem.setFocusable(false);rowItem.setFocusableInTouchMode(false);
   rowItem.setOnFocusChangeListener((view,f)->{bg.run();
    view.animate().scaleX(f?1.012f:1f).scaleY(f?1.012f:1f).setDuration(180).start();
    if(f)view.post(()->{android.graphics.Rect r=new android.graphics.Rect(0,0,view.getWidth(),view.getHeight());view.requestRectangleOnScreen(r,false);});});
   rowItem.setOnClickListener(v->showScoreDetail(item));
   LinearLayout.LayoutParams rp2=new LinearLayout.LayoutParams(-1,-2);rp2.setMargins(0,3,0,3);list.addView(rowItem,rp2);
   View sep=new View(this);sep.setBackgroundColor(dark?Color.argb(34,255,255,255):Color.argb(38,20,60,110));
   list.addView(sep,new LinearLayout.LayoutParams(-1,1));
   selRows.add(rowItem);
  }
  sv.addView(list);root.addView(sv,new LinearLayout.LayoutParams(-1,0,1));
  LinearLayout foot=panelFooter(d,null);root.addView(foot);showPanelFull(d,root);
  attachSelectable(d,sv,selRows,foot,idx->showScoreDetail(scoreList.get(idx)));
 }
 void showScoreDetail(NewsItem item){
  // item.link holds "detail text" or "detail text\tURL" when available.
  String detail=item.link==null?"":item.link;String url="";
  int tab=detail.indexOf('\t');
  if(tab>=0){url=detail.substring(tab+1).trim();detail=detail.substring(0,tab);}
  if(detail.trim().isEmpty())detail=bcPlain(item.title);
  if(url.startsWith("http")){showWeb(url,bcPlain(item.title));return;}
  showText("Λεπτομέρειες αγώνα",detail);
 }

 // v4.1: Google News RSS links are redirects; loading them raw in
 // the WebView lands on the Google consent page ("Πριν συνεχίσετε
 // στο Google") instead of the article. Resolve the real publisher
 // URL first (embedded-URL decode, redirect following with consent
 // cookies, and the batchexecute decode), then open that embedded.
 static final String GN_UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36";
 static final String GN_COOKIE="CONSENT=YES+cb.20240101-00-p0.el+FX+123; SOCS=CAISHAgBEhJnd3NfMjAyNDAxMDEtMF9SQzIaAmVuIAEaBgiA_LyaBg";
 boolean isGoogleNews(String u){
  try{String h=new URL(u).getHost().toLowerCase(Locale.US);
   return h.equals("news.google.com")||h.endsWith(".news.google.com");}catch(Exception e){return false;}
 }
 String gnId(String u){
  try{List<String> seg=Uri.parse(u).getPathSegments();
   for(int i=0;i<seg.size()-1;i++)
    if(seg.get(i).equals("articles")||seg.get(i).equals("read"))return seg.get(i+1);
   if(!seg.isEmpty())return seg.get(seg.size()-1);
  }catch(Exception e){}
  return "";
 }
 String publisherUrl(String u){
  // Accept only a real publisher URL: http(s), not a Google host.
  try{URL x=new URL(u);String h=x.getHost().toLowerCase(Locale.US);
   if(!(x.getProtocol().equals("http")||x.getProtocol().equals("https")))return null;
   if(h.contains("google.")||h.endsWith("gstatic.com")||h.endsWith("googleusercontent.com"))return null;
   return u;}catch(Exception e){return null;}
 }
 String decodeEmbedded(String id){
  // Older Google News ids embed the publisher URL in the base64.
  try{String b=id.replace('-','+').replace('_','/');
   while(b.length()%4!=0)b+="=";
   byte[] raw=android.util.Base64.decode(b,android.util.Base64.DEFAULT);
   String t=new String(raw,"ISO-8859-1");
   int i=t.indexOf("http");
   while(i>=0){
    int j=i;while(j<t.length()&&t.charAt(j)>32&&t.charAt(j)<127
      &&"\"'<>\\".indexOf(t.charAt(j))<0)j++;
    String cand=publisherUrl(t.substring(i,j));
    if(cand!=null)return cand;
    i=t.indexOf("http",i+4);
   }
  }catch(Exception e){}
  return null;
 }
 String[] httpFollow(String start){return httpFollow(start,true);}
 String[] httpFollowBody(String start){return httpFollow(start,false);}
 String[] httpFollow(String start,boolean stopAtPublisher){
  // GET following redirects manually, with consent cookies, so a
  // consent.google.com hop is unwrapped via its continue= target.
  // Returns {finalUrl, body}.
  String url=start;
  for(int hop=0;hop<8;hop++){
   HttpURLConnection c=null;
   try{
    c=(HttpURLConnection)new URL(url).openConnection();
    c.setInstanceFollowRedirects(false);
    c.setConnectTimeout(8000);c.setReadTimeout(8000);
    c.setRequestProperty("User-Agent",GN_UA);
    c.setRequestProperty("Accept-Language","el-GR,el;q=0.9,en;q=0.8");
    c.setRequestProperty("Cookie",GN_COOKIE);
    int code=c.getResponseCode();
    if(code>=300&&code<400){
     String loc=c.getHeaderField("Location");
     if(loc==null||loc.trim().isEmpty())break;
     String next=new URL(new URL(url),loc.trim()).toString();
     if(next.contains("consent.google.")){
      String cont=Uri.parse(next).getQueryParameter("continue");
      if(cont!=null&&!cont.trim().isEmpty())next=cont.trim();
     }
     if(stopAtPublisher){String pub=publisherUrl(next);
      if(pub!=null)return new String[]{pub,""};}
     url=next;continue;
    }
    StringBuilder sb=new StringBuilder();
    try{BufferedReader br=new BufferedReader(new InputStreamReader(c.getInputStream(),"UTF-8"));
     char[] buf=new char[8192];int n;
     while((n=br.read(buf))>0&&sb.length()<600000)sb.append(buf,0,n);
     br.close();}catch(Exception e){}
    return new String[]{url,sb.toString()};
   }catch(Exception e){break;}
   finally{if(c!=null)c.disconnect();}
  }
  return new String[]{url,""};
 }
 String attrVal(String html,String name){
  String key=name+"=\"";int i=html.indexOf(key);
  if(i<0)return null;i+=key.length();
  int j=html.indexOf('"',i);
  return j>i?html.substring(i,j):null;
 }
 String batchDecode(String id,String sg,String ts){
  // Current Google News ids need the batchexecute decode call.
  try{
   String inner="[\"garturlreq\",[[\"el-GR\",\"GR\",[\"FINANCE_TOP_INDICES\",\"WEB_TEST_1_0_0\"],null,null,1,1,\"GR:el\",null,180,null,null,null,null,null,0,null,null,[1608992183,723341000]],\"el-GR\",\"GR\",1,[2,3,4,8],1,0,\"655000234\",0,0,null,0],\""
     +id+"\","+ts+",\""+sg+"\"]";
   String freq="[[[\"Fbv4je\","+JSONObject.quote(inner)+",null,\"generic\"]]]";
   String body="f.req="+enc(freq)+"&";
   HttpURLConnection c=(HttpURLConnection)new URL(
     "https://news.google.com/_/DotsSplashUi/data/batchexecute?rpcids=Fbv4je&hl=el&gl=GR&ceid=GR:el").openConnection();
   c.setRequestMethod("POST");c.setDoOutput(true);
   c.setConnectTimeout(8000);c.setReadTimeout(8000);
   c.setRequestProperty("User-Agent",GN_UA);
   c.setRequestProperty("Content-Type","application/x-www-form-urlencoded;charset=UTF-8");
   c.setRequestProperty("Cookie",GN_COOKIE);
   OutputStream os=c.getOutputStream();os.write(body.getBytes("UTF-8"));os.close();
   StringBuilder sb=new StringBuilder();
   BufferedReader br=new BufferedReader(new InputStreamReader(c.getInputStream(),"UTF-8"));
   char[] buf=new char[8192];int n;
   while((n=br.read(buf))>0&&sb.length()<600000)sb.append(buf,0,n);
   br.close();c.disconnect();
   String t=sb.toString().replace("\\u003d","=").replace("\\u0026","&").replace("\\/","/");
   int i=t.indexOf("http");
   while(i>=0){
    int j=i;while(j<t.length()&&t.charAt(j)>32&&"\"'<>\\".indexOf(t.charAt(j))<0)j++;
    String cand=publisherUrl(t.substring(i,j));
    if(cand!=null)return cand;
    i=t.indexOf("http",i+4);
   }
  }catch(Exception e){}
  return null;
 }
 String resolveGoogleNews(String url){
  String id=gnId(url);
  if(!id.isEmpty()){
   String embedded=decodeEmbedded(id);
   if(embedded!=null)return embedded;
   String[] r=httpFollow("https://news.google.com/articles/"+id+"?hl=el&gl=GR&ceid=GR:el");
   String pub=publisherUrl(r[0]);
   if(pub!=null)return pub;
   String html=r[1]==null?"":r[1];
   String sg=attrVal(html,"data-n-a-sg"),ts=attrVal(html,"data-n-a-ts");
   if(sg!=null&&ts!=null){
    String dec=batchDecode(id,sg,ts);
    if(dec!=null)return dec;
   }
   String canon=attrVal(html,"rel=\"canonical\" href");
   if(canon==null){int ci=html.indexOf("rel=\"canonical\"");
    if(ci>=0)canon=attrVal(html.substring(ci),"href");}
   if(canon!=null){pub=publisherUrl(canon);if(pub!=null)return pub;}
  }
  String[] r2=httpFollow(url);
  return publisherUrl(r2[0]);
 }
 void openArticle(NewsItem item){
  if(item==null)return;
  String url=item.link==null?"":item.link.trim();
  String title=item.title==null?"Είδηση":item.title;
  String desc=sanitizeArticle(item.desc==null?"":item.desc);
  // v4.6: direct Greek RSS feeds carry description/full text.
  // If we already have real text, show it instantly: never blank,
  // never dependent on publisher page rendering (Eurohoops etc).
  if(desc.length()>=240){showReader(title,desc+(item.source.isEmpty()?"":"\n\n— "+item.source),url);return;}
  if(url.isEmpty()){
   showReader(title,desc.isEmpty()?title:desc,url);return;}
  Toast.makeText(this,"Φόρτωση άρθρου…",Toast.LENGTH_SHORT).show();
  new Thread(()->{
   String target=url;
   try{if(isGoogleNews(url)){String r=resolveGoogleNews(url);if(r!=null)target=r;}}catch(Exception e){}
   String[] reader=null;
   try{reader=fetchReader(target,title);}catch(Exception e){}
   final String ft=target;final String[] fr=reader;
   runOnUiThread(()->{
    if(fr!=null&&fr[1]!=null&&fr[1].trim().length()>80)showReader(fr[0],fr[1],ft);
    else if(desc.length()>40)showReader(title,desc+(item.source.isEmpty()?"":"\n\n— "+item.source),ft);
    else showReader(title,(desc.isEmpty()?"":desc+"\n\n")+"Δεν φορτώθηκε ολόκληρο το κείμενο από την πηγή αυτή τη στιγμή. Πατήστε «Άνοιγμα αρχικής σελίδας» για την αρχική σελίδα, ή Πίσω για άλλη είδηση.",ft);
   });
  }).start();
 }
 // v4.2 reader mode: many publisher pages render black/blank in
 // Android TV WebView (consent overlays, dark-mode CSS, heavy JS).
 // Fetch the article and extract clean text natively; the original
 // page stays available from the reader footer.

 // v4.7: strip script/code garbage (e.g. Google "use strict";
 // this.default_DotsSplashUi... / Closure Library) from article
 // text. Any paragraph that looks like code is dropped entirely.
 boolean looksLikeCode(String l){
  if(l==null)return true;
  String low=l.toLowerCase(Locale.US);
  String[] bad={"use strict","dotssplashui","closure library","function(","window=",
   "window.","document.","googletag","datalayer","gtag(","this.default","this.",
   "var ","const ","let ","=>","default_","_desktop_","copyright the",".js\"",
   "addEventListener","querySelector","innerHTML","console.","return ","{function",
   "news.google.","consent.google","batchexecute","garturlreq"};
  for(String b:bad)if(low.contains(b))return true;
  int greek=0,sym=0,letters=0;
  for(int i=0;i<l.length();i++){char c=l.charAt(i);
   if(c>='\u0370'&&c<='\u03FF')greek++;
   if(Character.isLetter(c))letters++;
   if("{}();=<>_\\|@#$%^&*+~`".indexOf(c)>=0)sym++;}
  if(l.length()>40&&greek==0&&sym>6)return true;
  if(l.length()>60&&letters>0&&greek*3<letters&&sym*12>l.length())return true;
  return false;
 }
 String sanitizeArticle(String body){
  if(body==null)return "";
  String t=body.replaceAll("(?is)<(script|style|noscript|iframe|svg|head)[^>]*>.*?(</\\1>|$)"," ")
               .replaceAll("(?is)<[^>]+>"," ");
  try{t=android.text.Html.fromHtml(t.replace("\n","<br>")).toString();}catch(Exception e){}
  StringBuilder out=new StringBuilder();
  for(String raw:t.split("\n")){
   String l=raw.replace('\u00a0',' ').replaceAll("\\s+"," ").trim();
   if(l.length()<12)continue;
   if(looksLikeCode(l))continue;
   if(out.length()>0)out.append("\n\n");
   out.append(l);
   if(out.length()>14000)break;
  }
  return out.toString().trim();
 }
 String cleanHtmlText(String h){
  if(h==null)return "";
  String t=h.replaceAll("(?is)<(script|style|noscript|iframe|svg|head)[^>]*>.*?(</\\1>|$)"," ")
   .replaceAll("(?is)<[^>]+>"," ");
  try{t=android.text.Html.fromHtml(t).toString();}catch(Exception e){}
  return t.replace('\u00a0',' ').replaceAll("\\s+"," ").trim();
 }
 String[] fetchReaderJina(String url,String fallbackTitle){
  // v4.5: text-extraction proxy fallback (same service already used
  // for the broadcasts programme) when the publisher page itself
  // yields no readable text (JS walls, consent, bot blocks).
  try{
   String[] r=httpFollowBody("https://r.jina.ai/"+url);
   String t=r[1]==null?"":r[1];
   if(t.length()<300)return null;
   String title=fallbackTitle==null?"Είδηση":fallbackTitle;
   StringBuilder out=new StringBuilder();
   for(String raw:t.split("\n")){
    String l=raw.trim();
    if(l.startsWith("Title:")){String tt=l.substring(6).trim();if(tt.length()>8)title=tt;continue;}
    if(l.startsWith("URL Source:")||l.startsWith("Published Time:")||l.startsWith("Markdown Content:"))continue;
    l=l.replaceAll("!\\[[^\\]]*\\]\\([^)]*\\)"," ")
       .replaceAll("\\[([^\\]]+)\\]\\([^)]*\\)","$1")
       .replaceAll("^#+\\s*","").replace("**","").trim();
    if(l.length()<35)continue;
    String low=l.toLowerCase(new Locale("el"));
    if(looksLikeCode(l))continue;
    if(low.contains("cookies")||low.contains("συνδρομ")&&l.length()<140)continue;
    if(out.length()>0)out.append("\n\n");
    out.append(l);
    if(out.length()>14000)break;
   }
   if(out.length()<200)return null;
   return new String[]{title,out.toString().trim()};
  }catch(Exception e){return null;}
 }
 String[] fetchReaderWp(String url,String fallbackTitle){
  // WordPress sites (Eurohoops, in.gr, many Greek portals):
  // REST API by slug returns full content.rendered, no JS/consent.
  try{
   Uri u=Uri.parse(url);List<String> seg=u.getPathSegments();
   String slug="";for(int i=seg.size()-1;i>=0;i--){String x=seg.get(i);
    if(!x.isEmpty()&&!x.matches("[0-9]+")){slug=x;break;}}
   if(slug.isEmpty())return null;
   String base=u.getScheme()+"://"+u.getHost();
   String[] eps={base+"/wp-json/wp/v2/posts?slug="+enc(slug),
                 base+"/wp-json/wp/v2/search?search="+URLEncoder.encode(slug.replace('-',' '),"UTF-8")+"&per_page=1"};
   for(String ep:eps){
    String[] r=httpFollowBody(ep);String j=r[1]==null?"":r[1].trim();
    if(!j.startsWith("["))continue;
    JSONArray a=new JSONArray(j);if(a.length()==0)continue;
    JSONObject o=a.getJSONObject(0);
    String title=fallbackTitle;
    JSONObject tt=o.optJSONObject("title");
    if(tt!=null){String t=cleanHtmlText(tt.optString("rendered",""));if(t.length()>8)title=t;}
    String body="";
    JSONObject cc=o.optJSONObject("content");
    if(cc!=null)body=htmlToParagraphs(cc.optString("rendered",""));
    if(body.length()<200){JSONObject ex=o.optJSONObject("excerpt");
     if(ex!=null)body=htmlToParagraphs(ex.optString("rendered",""));}
    if(body.length()>=200)return new String[]{title,body};
   }
  }catch(Exception e){}
  return null;
 }
 String[] fetchReaderAmp(String url,String fallbackTitle){
  String[] vars={url+(url.endsWith("/")?"amp/":"/amp/"),url+(url.contains("?")?"&output=1":"?output=1"),url+(url.contains("?")?"&amp=1":"?amp=1")};
  for(String v:vars){
   try{String[] r=httpFollowBody(v);String html=r[1]==null?"":r[1];
    if(html.length()<800)continue;
    String body=htmlToParagraphs(html.replaceAll("(?is)<(script|style|nav|header|footer|aside)[^>]*>.*?</\\1>"," "));
    if(body.length()>=350)return new String[]{fallbackTitle,body};
   }catch(Exception e){}
  }
  return null;
 }
 String htmlToParagraphs(String h){
  if(h==null)return "";
  String t=h.replaceAll("(?is)<br\\s*/?>","\n")
   .replaceAll("(?is)</(p|h2|h3|li|div|blockquote)>","\n\n");
  t=cleanHtmlTextKeepLines(t);
  StringBuilder out=new StringBuilder();java.util.HashSet<String> seen=new java.util.HashSet<>();
  for(String raw:t.split("\n")){
   String l=raw.trim();
   if(l.length()<25)continue;
   String low=l.toLowerCase(new Locale("el"));
   if(looksLikeCode(l))continue;
   if(low.contains("cookies")||low.startsWith("διαβάστε")&&l.length()<90)continue;
   if(seen.contains(l))continue;seen.add(l);
   if(out.length()>0)out.append("\n\n");out.append(l);
   if(out.length()>14000)break;
  }
  return out.toString().trim();
 }
 String cleanHtmlTextKeepLines(String h){
  String t=h.replaceAll("(?is)<(script|style|noscript|iframe|svg|head)[^>]*>.*?(</\\1>|$)"," ")
   .replaceAll("(?is)<[^>]+>"," ");
  try{t=android.text.Html.fromHtml(t.replace("\n","<br>")).toString();}catch(Exception e){}
  return t.replace('\u00a0',' ').replaceAll("[ \\t]+"," ");
 }
 String[] fetchReader(String url,String fallbackTitle){
  // v4.5 BUGFIX: httpFollow() stopped at the first publisher
  // redirect and returned an EMPTY body, so extraction failed and
  // the article opened as a blank dark WebView. Follow every
  // redirect and actually download the article page.
  String[] r=httpFollowBody(url);
  String html=r[1]==null?"":r[1];
  if(html.length()<500){
   String[] wp=fetchReaderWp(url,fallbackTitle);if(wp!=null)return wp;
   String[] amp=fetchReaderAmp(url,fallbackTitle);if(amp!=null)return amp;
   return fetchReaderJina(url,fallbackTitle);}
  String title=fallbackTitle==null?"Είδηση":fallbackTitle;
  java.util.regex.Matcher og=java.util.regex.Pattern.compile("(?is)property=\"og:title\"[^>]*content=\"([^\"]+)\"").matcher(html);
  if(og.find()){String t=cleanHtmlText(og.group(1));if(t.length()>8)title=t;}
  String body=html.replaceAll("(?is)<script.*?</script>"," ")
   .replaceAll("(?is)<style.*?</style>"," ")
   .replaceAll("(?is)<(nav|header|footer|aside|form|noscript|svg|iframe)[^>]*>.*?</\\1>"," ");
  // Prefer article/main region when present.
  java.util.regex.Matcher reg=java.util.regex.Pattern.compile("(?is)<(article|main)[^>]*>(.*?)</\\1>").matcher(body);
  String region=body;int best=0;
  while(reg.find()){if(reg.group(2).length()>best){best=reg.group(2).length();region=reg.group(2);}}
  StringBuilder out=new StringBuilder();
  java.util.HashSet<String> seen=new java.util.HashSet<>();
  java.util.regex.Matcher m=java.util.regex.Pattern.compile("(?is)<(p|h2|h3|li)[^>]*>(.*?)</\\1>").matcher(region);
  while(m.find()&&out.length()<14000){
   String t=cleanHtmlText(m.group(2));
   if(t.length()<28)continue;
   String low=t.toLowerCase(new Locale("el"));
   if(looksLikeCode(t))continue;
   if(low.contains("cookies")||low.contains("συνδρομ")&&t.length()<120)continue;
   if(seen.contains(t))continue;seen.add(t);
   if(out.length()>0)out.append("\n\n");
   out.append(t);
  }
  if(out.length()<350){
   // JSON-LD articleBody fallback.
   java.util.regex.Matcher jb=java.util.regex.Pattern.compile("\"articleBody\"\\s*:\\s*\"((?:\\\\.|[^\"\\\\])*)\"").matcher(html);
   if(jb.find()){
    try{String t=new JSONObject("{\"x\":\""+jb.group(1)+"\"}").optString("x","");
     t=cleanHtmlText(t);if(t.length()>out.length()){out.setLength(0);out.append(t);}}catch(Exception e){}
   }
  }
  // og:description as lead paragraph when extraction is thin.
  if(out.length()<900){
   java.util.regex.Matcher ogd=java.util.regex.Pattern.compile("(?is)property=\"og:description\"[^>]*content=\"([^\"]+)\"").matcher(html);
   if(ogd.find()){String dd=cleanHtmlText(ogd.group(1));
    if(dd.length()>60&&!out.toString().contains(dd.substring(0,Math.min(40,dd.length()))))
     out.insert(0,dd+(out.length()>0?"\n\n":""));}
  }
  if(out.length()<900){
   String[] wp=fetchReaderWp(url,title);
   if(wp!=null&&wp[1].length()>out.length())return wp;
   String[] amp=fetchReaderAmp(url,title);
   if(amp!=null&&amp[1].length()>out.length())return amp;
  }
  if(out.length()<600){
   String[] j=fetchReaderJina(url,title);
   if(j!=null&&j[1].length()>out.length())return j;
  }
  return new String[]{title,sanitizeArticle(out.toString())};
 }
 void showReader(String title,String body,String url){
  // v4.4: article reader is always dark (dark view), white text
  // on dark glass, regardless of the light/dark theme choice.
  Dialog d=glassDialog();
  LinearLayout root=panelRoot(title,"ΛΕΙΤΟΥΡΓΙΑ ΑΝΑΓΝΩΣΗΣ · ΣΚΟΥΡΑ ΕΜΦΑΝΙΣΗ · ▲▼ ΚΥΛΙΣΗ");
  root.setTag("keepBg");root.setBackground(grad(new int[]{Color.argb(255,10,16,34),Color.argb(255,6,10,24),Color.argb(255,12,20,44)},0));
  for(int i=0;i<root.getChildCount();i++){View c=root.getChildAt(i);
   if(c instanceof TextView)((TextView)c).setTextColor(Color.WHITE);
   if(c instanceof LinearLayout)for(int j=0;j<((LinearLayout)c).getChildCount();j++){
    View cc=((LinearLayout)c).getChildAt(j);
    if(cc instanceof TextView)((TextView)cc).setTextColor(Color.WHITE);}}
  ScrollView sv=new ScrollView(this);sv.setFillViewport(true);
  String cleanBody=sanitizeArticle(body);
  if(cleanBody.length()<20)cleanBody="Δεν φορτώθηκε ολόκληρο το κείμενο από την πηγή αυτή τη στιγμή. Πατήστε «Άνοιγμα αρχικής σελίδας» για την αρχική σελίδα, ή Πίσω για άλλη είδηση.";
  TextView x=tv(cleanBody,23,false,Color.argb(242,238,244,252));x.setLineSpacing(8f,1.35f);x.setPadding(26,22,26,30);
  sv.addView(x);root.addView(sv,new LinearLayout.LayoutParams(-1,0,1));
  Button orig=panelButton("Άνοιγμα αρχικής σελίδας",v->{d.dismiss();showWeb(url,title);});
  root.addView(panelFooter(d,orig));showPanelFull(d,root);
  d.setOnKeyListener((dialog,code,ev)->{
   if(ev.getAction()==KeyEvent.ACTION_DOWN){
    if(code==KeyEvent.KEYCODE_DPAD_DOWN){sv.smoothScrollBy(0,dp(180));return true;}
    if(code==KeyEvent.KEYCODE_DPAD_UP){sv.smoothScrollBy(0,-dp(180));return true;}
    if(code==KeyEvent.KEYCODE_BACK){d.dismiss();return true;}
   }
   return false;
  });
 }
 // v4.2: calendar/Gmail rows are selectable (▲▼ + OK), like news.
 // Gmail/account row opens Gmail (app if installed, else consent /
 // embedded Gmail); calendar rows open the calendar app if present.
 void showGoogle(){
  String body=fullGoogle==null?"":fullGoogle.trim();
  if(body.isEmpty()||body.equals("Φόρτωση…")){showText("Google / Ημερολόγιο",body);return;}
  final List<String> lines=new ArrayList<>();
  for(String raw:body.split("\n")){String l=raw.trim();if(!l.isEmpty())lines.add(l);}
  if(lines.isEmpty()){showText("Google / Ημερολόγιο",body);return;}
  Dialog d=glassDialog();
  LinearLayout root=panelRoot("Google / Ημερολόγιο","ΕΠΟΜΕΝΕΣ 7 ΗΜΕΡΕΣ · ▲▼ ΕΠΙΛΟΓΗ · OK ΛΕΠΤΟΜΕΡΕΙΕΣ");
  ScrollView sv=new ScrollView(this);sv.setFillViewport(true);
  LinearLayout list=new LinearLayout(this);list.setOrientation(LinearLayout.VERTICAL);list.setPadding(2,8,2,8);
  List<View> selRows=new ArrayList<>();
  for(String line:lines){
   LinearLayout rowItem=row();rowItem.setGravity(Gravity.CENTER_VERTICAL);rowItem.setPadding(22,18,22,18);
   View dot=new View(this);GradientDrawable dd=new GradientDrawable();dd.setShape(GradientDrawable.OVAL);
   dd.setColor(line.contains("Gmail")||line.contains("@")?Color.rgb(255,105,97):Color.rgb(96,190,255));
   LinearLayout.LayoutParams dp2=new LinearLayout.LayoutParams(9,9);dp2.setMargins(2,0,20,0);rowItem.addView(dot,dp2);dot.setBackground(dd);
   TextView x=tv(line,21,false,panelFg());x.setLineSpacing(5f,1.22f);
   rowItem.addView(x,new LinearLayout.LayoutParams(0,-2,1));
   TextView chev=tv("›",24,false,panelMuted());chev.setPadding(14,0,2,0);rowItem.addView(chev);
   rowItem.setFocusable(false);rowItem.setFocusableInTouchMode(false);
   final String fl=line;
   rowItem.setOnClickListener(v->googleRowAction(fl));
   LinearLayout.LayoutParams rp2=new LinearLayout.LayoutParams(-1,-2);rp2.setMargins(0,3,0,3);list.addView(rowItem,rp2);
   View sep=new View(this);sep.setBackgroundColor(dark?Color.argb(34,255,255,255):Color.argb(38,20,60,110));
   list.addView(sep,new LinearLayout.LayoutParams(-1,1));
   selRows.add(rowItem);
  }
  sv.addView(list);root.addView(sv,new LinearLayout.LayoutParams(-1,0,1));
  LinearLayout foot=panelFooter(d,null);root.addView(foot);showPanelFull(d,root);
  attachSelectable(d,sv,selRows,foot,idx->googleRowAction(lines.get(idx)));
 }
 void googleRowAction(String line){
  String acc=sp.getString("gaccount",null);
  if(line.contains("Gmail")||line.contains("@")||line.startsWith("✉")){
   // v4.9: Gmail API needs a Google-registered OAuth client; for a
   // sideloaded launcher the token is refused no matter the consent.
   // Working path on TV: notification access (recent email subjects).
   if(line.contains("ενεργοποίηση email")||line.contains("ειδοποιήσεις")){
    if(pendingConsent!=null){try{startActivityForResult(pendingConsent,80);pendingConsent=null;return;}catch(Exception e){pendingConsent=null;}}
    openNotifAccess();return;
   }
   if(acc==null&&!line.startsWith("✉")){connectGoogle();return;}
   if(line.contains("άδεια")||line.contains("δεν διαβάστηκε")||line.contains("επιβεβαιώστε")){
    if(pendingConsent!=null){try{startActivityForResult(pendingConsent,80);pendingConsent=null;return;}catch(Exception e){pendingConsent=null;}}
    if(acc!=null)requestGmailConsent(acc);else openNotifAccess();
    return;
   }
   for(String pkg:new String[]{"com.google.android.gm","com.google.android.gm.lite"}){
    Intent i=getPackageManager().getLeanbackLaunchIntentForPackage(pkg);
    if(i==null)i=getPackageManager().getLaunchIntentForPackage(pkg);
    if(i!=null){try{startActivity(i);return;}catch(Exception e){}}
   }
   // v4.4: no web landing page. Native dark panel with the
   // account/unread/recent data already fetched by the launcher.
   showText("Gmail — "+acc,fullGoogle+"\n\n✉ Τα στοιχεία διαβάζονται απευθείας από τον λογαριασμό σας στη συσκευή, σε σκούρο panel του launcher. Δεν ανοίγει σελίδα Google στον browser.");
   return;
  }
  if(line.contains("Σύνδεση Google")||line.contains("πατήστε")){connectGoogle();return;}
  for(String pkg:new String[]{"com.google.android.calendar","com.android.calendar"}){
   Intent i=getPackageManager().getLeanbackLaunchIntentForPackage(pkg);
   if(i==null)i=getPackageManager().getLaunchIntentForPackage(pkg);
   if(i!=null){try{startActivity(i);return;}catch(Exception e){}}
  }
  // v4.4: native dark calendar data, no Google web landing page.
  showText("Ημερολόγιο Google",fullGoogle+"\n\n📅 Τα γεγονότα διαβάζονται απευθείας από το ημερολόγιο της συσκευής, σε σκούρο panel του launcher.");
 }
 void showWeb(String url,String title){
  Dialog d=glassDialog();
  LinearLayout root=new LinearLayout(this);root.setOrientation(LinearLayout.VERTICAL);
  root.setPadding(28,22,28,22);root.setBackground(panelGlass());root.setElevation(30f);
  LinearLayout head=row();
  final WebView wv=new WebView(this);
  Button backBtn=panelButton("← Πίσω",v->{if(wv.canGoBack())wv.goBack();else d.dismiss();});
  backBtn.setTextSize(17);backBtn.setFocusable(false);backBtn.setFocusableInTouchMode(false);
  LinearLayout.LayoutParams bbp=new LinearLayout.LayoutParams(-2,58);bbp.setMargins(0,0,18,0);
  head.addView(backBtn,bbp);
  TextView t=tv(title==null||title.isEmpty()?"Είδηση":title,19,true,panelFg());
  t.setSingleLine(true);t.setEllipsize(android.text.TextUtils.TruncateAt.END);
  head.addView(t,new LinearLayout.LayoutParams(0,-2,1));
  TextView hint=tv("▲▼ κύλιση · Πίσω τηλεχειριστηρίου: επιστροφή",14,false,panelMuted());hint.setPadding(18,0,0,0);head.addView(hint);
  root.addView(head);
  wv.setBackgroundColor(Color.rgb(8,12,26));wv.setLayerType(View.LAYER_TYPE_HARDWARE,null);
  WebSettings ws=wv.getSettings();ws.setJavaScriptEnabled(true);ws.setDomStorageEnabled(true);
  ws.setLoadWithOverviewMode(true);ws.setUseWideViewPort(true);ws.setTextZoom(110);ws.setMediaPlaybackRequiresUserGesture(false);ws.setMixedContentMode(WebSettings.MIXED_CONTENT_ALWAYS_ALLOW);ws.setCacheMode(WebSettings.LOAD_DEFAULT);ws.setBuiltInZoomControls(true);ws.setDisplayZoomControls(false);
  ws.setUserAgentString(GN_UA);
  // Preset Google consent cookies so no consent page interrupts.
  try{android.webkit.CookieManager cm=android.webkit.CookieManager.getInstance();cm.setAcceptCookie(true);
   cm.setAcceptThirdPartyCookies(wv,true);
   String[] hosts={"https://news.google.com","https://consent.google.com","https://www.google.com","https://www.google.gr"};
   for(String h:hosts){
    cm.setCookie(h,"CONSENT=YES+cb.20240101-00-p0.el+FX+123; Domain=.google.com; Path=/");
    cm.setCookie(h,"SOCS=CAISHAgBEhJnd3NfMjAyNDAxMDEtMF9SQzIaAmVuIAEaBgiA_LyaBg; Domain=.google.com; Path=/");
   }
   cm.flush();}catch(Exception e){}
  wv.setWebViewClient(new WebViewClient(){
   boolean intercept(WebView view,String u){
    if(u==null)return false;
    if(u.contains("consent.google.")){
     String cont=Uri.parse(u).getQueryParameter("continue");
     if(cont!=null&&!cont.trim().isEmpty()){view.loadUrl(cont.trim());return true;}
     return true;
    }
    if(isGoogleNews(u)){
     new Thread(()->{String r=null;try{r=resolveGoogleNews(u);}catch(Exception e){}
      final String target=r!=null?r:u;
      view.post(()->{if(!target.equals(u))view.loadUrl(target);});}).start();
     return true;
    }
    return false;
   }
   public boolean shouldOverrideUrlLoading(WebView view,String u){return intercept(view,u);}
   public boolean shouldOverrideUrlLoading(WebView view,WebResourceRequest req){
    return intercept(view,req.getUrl().toString());}
   public void onPageStarted(WebView view,String u,android.graphics.Bitmap fav){
    if(u!=null&&u.contains("consent.google.")){
     String cont=Uri.parse(u).getQueryParameter("continue");
     if(cont!=null&&!cont.trim().isEmpty())view.loadUrl(cont.trim());
    }
   }
   public void onPageFinished(WebView view,String u){
    // v4.4: force readable DARK rendering; kill consent/cookie overlays
    // that leave a black/blank page on Android TV WebView.
    // v4.8: original page must be DARK too (screenshot: white page).
    // Universal dark: every container transparent on dark body,
    // light text everywhere, images/video untouched. Re-applied
    // delayed for late embeds (X/Twitter cards etc.).
    String darkJs="(function(){function dk(){try{"
     +"var m=document.querySelector('meta[name=color-scheme]')||document.createElement('meta');m.name='color-scheme';m.content='dark';document.head&&document.head.appendChild(m);"
     +"var s=document.getElementById('gr-dark')||document.createElement('style');s.id='gr-dark';"
     +"s.innerHTML='html{background:#0b1220!important;color-scheme:dark!important}body{background:#0b1220!important;color:#e8eef7!important;opacity:1!important;visibility:visible!important}"
     +"body *:not(img):not(video):not(canvas):not(svg):not(path){background-color:transparent!important;background-image:none!important;color:#e8eef7!important;border-color:#33415e!important;box-shadow:none!important}"
     +"body a,body a *{color:#7cc4ff!important}img,video{max-width:100%!important;height:auto!important;opacity:1!important}"
     +"input,textarea,select,button{background:#16233f!important;color:#e8eef7!important}';"
     +"document.head&&document.head.appendChild(s);"
     +"document.querySelectorAll('[id*=cookie i],[class*=cookie i],[id*=consent i],[class*=consent i],[class*=paywall i]').forEach(function(e){e.style.display='none'});"
     +"document.documentElement.style.overflow='auto';document.body&&(document.body.style.overflow='auto');"
     +"}catch(e){}}dk();setTimeout(dk,800);setTimeout(dk,2500);})();";
    try{view.evaluateJavascript(darkJs,null);}catch(Exception e){}
   }
  });
  wv.setWebChromeClient(new WebChromeClient(){
   public void onReceivedTitle(WebView view,String ttl){if(ttl!=null&&!ttl.trim().isEmpty())t.setText(ttl);}
  });
  wv.setFocusable(true);wv.setFocusableInTouchMode(true);
  LinearLayout.LayoutParams wp=new LinearLayout.LayoutParams(-1,0,1);wp.setMargins(0,16,0,0);root.addView(wv,wp);
  int sw=getResources().getDisplayMetrics().widthPixels;int sh=getResources().getDisplayMetrics().heightPixels;
  root.setBackground(panelGlassFull());d.setContentView(root,new ViewGroup.LayoutParams(-1,-1));
  d.setOnKeyListener((dialog,code,ev)->{
   if(ev.getAction()==KeyEvent.ACTION_DOWN&&
      (code==KeyEvent.KEYCODE_DPAD_LEFT||code==KeyEvent.KEYCODE_DPAD_RIGHT||
       code==KeyEvent.KEYCODE_DPAD_UP||code==KeyEvent.KEYCODE_DPAD_DOWN||
       code==KeyEvent.KEYCODE_DPAD_CENTER||code==KeyEvent.KEYCODE_ENTER||
       code==KeyEvent.KEYCODE_NUMPAD_ENTER||code==KeyEvent.KEYCODE_SPACE)){
    String act=code==KeyEvent.KEYCODE_DPAD_LEFT?"left":
     code==KeyEvent.KEYCODE_DPAD_RIGHT?"right":
     code==KeyEvent.KEYCODE_DPAD_UP?"up":
     code==KeyEvent.KEYCODE_DPAD_DOWN?"down":"ok";
    try{wv.evaluateJavascript("window.__grTvNav&&window.__grTvNav('"+act+"')",null);}catch(Exception e){}
    wv.requestFocus();return true;}
   if(code==KeyEvent.KEYCODE_BACK&&ev.getAction()==KeyEvent.ACTION_DOWN){
    if(wv.canGoBack()){wv.goBack();return true;}
    d.dismiss();return true;
   }
   return false;
  });
  d.setOnDismissListener(dialog->{try{wv.stopLoading();wv.destroy();}catch(Exception e){}});
  d.show();
  if(d.getWindow()!=null){d.getWindow().setLayout(-1,-1);d.getWindow().setDimAmount(0f);}
  wv.loadUrl(url);
  wv.postDelayed(()->wv.requestFocus(),150);
 }
 void showList(String title,String[] items,Pick pick){showListAt(title,items,0,pick);}
 void showListAt(String title,String[] items,int start,Pick pick){showListSized(title,items,start,20,pick);}
 void showListSized(String title,String[] items,int start,int textSp,Pick pick){
  Dialog d=glassDialog();LinearLayout root=panelRoot(title,"ΕΠΙΛΟΓΗ ΜΕ ΤΗΛΕΧΕΙΡΙΣΤΗΡΙΟ");
  ScrollView sv=new ScrollView(this);LinearLayout list=new LinearLayout(this);list.setOrientation(LinearLayout.VERTICAL);list.setPadding(2,10,2,10);
  List<View> selRows=new ArrayList<>();
  for(int i=0;i<items.length;i++){
   final int idx=i;Button b=new Button(this);b.setText(items[i]);b.setTextSize(textSp);b.setAllCaps(false);b.setGravity(Gravity.LEFT|Gravity.CENTER_VERTICAL);
   b.setTypeface(Typeface.create("sans-serif",Typeface.NORMAL));b.setTextColor(panelFg());b.setPadding(28,16,28,16);b.setIncludeFontPadding(true);b.setLineSpacing(3f,1.18f);b.setMaxLines(2);
   Runnable bg=()->{GradientDrawable g=b.isFocused()?(dark?grad(new int[]{alpha(darken(accent(),26),205),alpha(darken(accent(),74),195)},22):grad(new int[]{Color.argb(245,255,255,255),Color.argb(235,222,238,255)},22)):grad(new int[]{Color.argb(0,0,0,0),Color.argb(0,0,0,0)},22);
    g.setStroke(b.isFocused()?2:0,Color.argb(220,255,255,255));b.setBackground(g);};
   bg.run();b.setFocusable(false);b.setFocusableInTouchMode(false);
   b.setOnClickListener(v->{d.dismiss();pick.onPick(idx);});
   LinearLayout.LayoutParams bp=new LinearLayout.LayoutParams(-1,80);bp.setMargins(0,4,0,4);list.addView(b,bp);
   selRows.add(b);
  }
  sv.addView(list);root.addView(sv,new LinearLayout.LayoutParams(-1,0,1));
  LinearLayout foot=panelFooter(d,null);root.addView(foot);showPanelFull(d,root);
  attachSelectableAt(d,sv,selRows,foot,start,idx->{d.dismiss();pick.onPick(idx);});
 }
 // v7.56 «ομορφιές»: dark-gentle card rows for «Ρύθμιση Muse»
 void showListPretty(String title,String subtitle,String[] items,Pick pick){
  Dialog d=glassDialog();LinearLayout root=panelRoot(title,subtitle);
  ScrollView sv=new ScrollView(this);LinearLayout list=new LinearLayout(this);
  list.setOrientation(LinearLayout.VERTICAL);list.setPadding(2,10,2,10);
  List<View> selRows=new ArrayList<>();
  for(int i=0;i<items.length;i++){
   final int idx=i;Button b=new Button(this);b.setText(items[i]);
   b.setTextSize(21);b.setAllCaps(false);
   b.setGravity(Gravity.LEFT|Gravity.CENTER_VERTICAL);
   b.setTypeface(Typeface.create("sans-serif-medium",Typeface.NORMAL));
   b.setTextColor(Color.rgb(226,240,232));b.setPadding(30,16,30,16);
   b.setIncludeFontPadding(true);b.setLineSpacing(3f,1.18f);b.setMaxLines(2);
   b.setTag("museRow");b.setFocusable(false);b.setFocusableInTouchMode(false);
   b.setOnClickListener(v->{d.dismiss();pick.onPick(idx);});
   LinearLayout.LayoutParams bp=new LinearLayout.LayoutParams(-1,82);
   bp.setMargins(0,5,0,5);list.addView(b,bp);selRows.add(b);
  }
  sv.addView(list);root.addView(sv,new LinearLayout.LayoutParams(-1,0,1));
  LinearLayout foot=panelFooter(d,null);root.addView(foot);showPanelFull(d,root);
  attachSelectableAt(d,sv,selRows,foot,0,idx->{d.dismiss();pick.onPick(idx);});
 }
 void editNote(){
  Dialog d=glassDialog();LinearLayout root=panelRoot("Σημειώσεις","ΣΗΜΕΙΩΣΗ · ΛΙΣΤΑ · ΥΠΕΝΘΥΜΙΣΗ");
  EditText e=new EditText(this);e.setText(sp.getString("note",""));e.setHint("Γράψτε σημείωση…");e.setTextSize(23);e.setTextColor(panelFg());
  e.setHintTextColor(panelMuted());e.setPadding(30,24,30,24);e.setGravity(Gravity.TOP);e.setMinLines(4);
  GradientDrawable eg=dark?grad(new int[]{Color.argb(150,16,30,58),Color.argb(140,10,22,46)},24):grad(new int[]{Color.argb(235,255,255,255),Color.argb(225,238,246,255)},24);
  eg.setStroke(1,dark?Color.argb(90,190,220,255):Color.argb(110,120,160,210));e.setBackground(eg);
  LinearLayout.LayoutParams ep=new LinearLayout.LayoutParams(-1,0,1);ep.setMargins(0,22,0,0);root.addView(e,ep);
  Button save=panelButton("Αποθήκευση",v->{sp.edit().putString("note",e.getText().toString()).apply();if(wNote!=null)wNote.setText(noteText());d.dismiss();});
  root.addView(panelFooter(d,save));showPanel(d,root);e.postDelayed(()->e.requestFocus(),100);
 }

 // v4.4: memory clean button. Kills background processes of
 // user-installed apps only; never the launcher itself, never
 // system apps, never the current home app. Foreground app is
 // not touched by killBackgroundProcesses; some services may
 // restart themselves, which the panel states honestly.
 void showMemory(){
  // v4.8: compact memory panel. The fixed-height (84%) panel cut
  // off the last bullet, the clean button and the footer. Smaller
  // sizes/gaps in this panel only, info in a weight-1 ScrollView
  // so the button + «Κλείσιμο» footer are always visible, before
  // and after cleaning (result starts GONE, then takes its space
  // from the ScrollView, never from the button/footer).
  Dialog d=glassDialog();
  LinearLayout root=panelRoot("Μνήμη συσκευής","ΚΑΘΑΡΙΣΜΟΣ ΕΦΑΡΜΟΓΩΝ ΠΑΡΑΣΚΗΝΙΟΥ · OK ΚΑΘΑΡΙΣΜΟΣ");
  root.setPadding(40,24,40,20);
  try{LinearLayout head=(LinearLayout)root.getChildAt(0);
   ((TextView)head.getChildAt(1)).setTextSize(26);
   ((TextView)root.getChildAt(1)).setTextSize(13);
   LinearLayout.LayoutParams rp=(LinearLayout.LayoutParams)root.getChildAt(2).getLayoutParams();
   rp.setMargins(0,10,0,4);}catch(Exception e){}
  TextView big=tv(memText(),26,true,panelFg());big.setPadding(20,10,20,2);root.addView(big);
  TextView info=tv("Πατήστε OK στο «Καθαρισμός μνήμης» για να κλείσουν οι εφαρμογές παρασκηνίου που δεν χρησιμοποιείτε.\n• Ο launcher ΔΕΝ κλείνει.\n• Οι εφαρμογές συστήματος ΔΕΝ κλείνουν.\n• Η εφαρμογή που βλέπετε τώρα δεν πειράζεται.\n• Καμία διαγραφή· απλώς κλείνουν και ξανανοίγουν κανονικά.\n• Κάποιες υπηρεσίες μπορεί να ξαναξεκινήσουν μόνες τους.",17,false,panelMuted());
  info.setLineSpacing(3f,1.15f);info.setPadding(20,6,20,6);
  ScrollView infoSv=new ScrollView(this);infoSv.setFillViewport(true);
  infoSv.addView(info);root.addView(infoSv,new LinearLayout.LayoutParams(-1,0,1));
  TextView result=tv("",17,true,Color.rgb(52,211,153));result.setLineSpacing(3f,1.15f);
  result.setPadding(20,6,20,2);result.setVisibility(View.GONE);root.addView(result);
  LinearLayout cleanRow=row();cleanRow.setGravity(Gravity.CENTER);cleanRow.setPadding(18,12,18,12);
  TextView ct=tv("🧹  Καθαρισμός μνήμης",21,true,panelFg());ct.setGravity(Gravity.CENTER);
  cleanRow.addView(ct);cleanRow.setFocusable(false);cleanRow.setFocusableInTouchMode(false);
  Runnable doClean=()->{
   long[] r=cleanMemory();
   big.setText(memText());
   if(wMem!=null)wMem.setText(memText());
   String msg="✅ Έκλεισαν "+r[0]+" εφαρμογές παρασκηνίου"
     +(r[1]>0?" · ελεύθερη μνήμη +"+(r[1]/1048576)+" MB":"")
     +" · Τώρα: "+memText()+"\nΟ launcher και το σύστημα δεν πειράχτηκαν.";
   result.setText(msg);result.setVisibility(View.VISIBLE);
   Toast.makeText(this,"Καθαρισμός μνήμης: "+r[0]+" εφαρμογές έκλεισαν",Toast.LENGTH_LONG).show();
  };
  cleanRow.setOnClickListener(v->doClean.run());
  LinearLayout.LayoutParams crp=new LinearLayout.LayoutParams(-1,-2);crp.setMargins(10,6,10,2);
  root.addView(cleanRow,crp);
  ScrollView dummy=new ScrollView(this);
  LinearLayout foot=panelFooter(d,null);
  ((LinearLayout.LayoutParams)foot.getLayoutParams()).setMargins(0,8,0,0);
  root.addView(foot);showPanelFull(d,root);
  List<View> rows=new ArrayList<>();rows.add(cleanRow);
  attachSelectable(d,dummy,rows,foot,idx->doClean.run());
 }
 long[] cleanMemory(){
  ActivityManager am=(ActivityManager)getSystemService(ACTIVITY_SERVICE);
  ActivityManager.MemoryInfo before=new ActivityManager.MemoryInfo();am.getMemoryInfo(before);
  String own=getPackageName();
  java.util.HashSet<String> keep=new java.util.HashSet<>();
  keep.add(own);
  try{Intent home=new Intent(Intent.ACTION_MAIN);home.addCategory(Intent.CATEGORY_HOME);
   ResolveInfo h=getPackageManager().resolveActivity(home,0);
   if(h!=null&&h.activityInfo!=null)keep.add(h.activityInfo.packageName);}catch(Exception e){}
  try{String ime=android.provider.Settings.Secure.getString(getContentResolver(),android.provider.Settings.Secure.DEFAULT_INPUT_METHOD);
   if(ime!=null)keep.add(ime.split("/")[0]);}catch(Exception e){}
  int killed=0;
  try{
   for(ApplicationInfo ai:getPackageManager().getInstalledApplications(0)){
    String pkg=ai.packageName;
    if(pkg==null||keep.contains(pkg))continue;
    if((ai.flags&ApplicationInfo.FLAG_SYSTEM)!=0)continue;
    if((ai.flags&ApplicationInfo.FLAG_UPDATED_SYSTEM_APP)!=0)continue;
    try{am.killBackgroundProcesses(pkg);killed++;}catch(Exception e){}
   }
  }catch(Exception e){}
  try{Thread.sleep(350);}catch(Exception e){}
  ActivityManager.MemoryInfo after=new ActivityManager.MemoryInfo();am.getMemoryInfo(after);
  long freed=Math.max(0,after.availMem-before.availMem);
  return new long[]{killed,freed};
 }
 String memText(){try{ActivityManager am=(ActivityManager)getSystemService(ACTIVITY_SERVICE);ActivityManager.MemoryInfo mi=new ActivityManager.MemoryInfo();am.getMemoryInfo(mi);
  long used=mi.totalMem-mi.availMem;int pct=(int)(used*100/Math.max(1,mi.totalMem));
  return pct+"%  •  "+(used/1048576)+" MB / "+(mi.totalMem/1048576)+" MB";}catch(Exception e){return "—";}}
 void openUrl(String url){stopRadio();if(mmPlaying)mmStop();try{startActivity(new Intent(Intent.ACTION_VIEW,Uri.parse(url)));}catch(Exception e){Toast.makeText(this,"Δεν βρέθηκε browser για άνοιγμα",Toast.LENGTH_LONG).show();}}
 String cityName(){int i=sp.getInt("city",0);if(i<0||i>=cities.length)i=0;return cities[i][0];} String team(){return sp.getString("team","Όλες");} String sport(){return sp.getString("sport","Όλα");}

 JSONArray defaultDock(){
  // v3.1: default dock contains ONLY services whose app is actually
  // installed on this device. No Nova/Cosmote/etc. tile if the app
  // is not installed; the user can add any installed app with +.
  String[][] media={
   {"ERTFLIX","#0B5FA5"},{"Magenta TV","#E20074"},
   {"COSMOTE TV","#E20074"},
   {"EON / Nova","#6C1BD1"},{"NETFLIX","#141414"},
   {"Disney+","#113CCF"},{"HBO max","#002BE7"},
   {"prime video","#00A8E1"},{"YouTube","#FF0000"}};
  JSONArray a=new JSONArray();Set<String> seen=new HashSet<>();
  try{for(String[] m:media){
   ResolveInfo ri=findInstalledFor(m[0]);
   if(ri==null)continue;
   String pkg=ri.activityInfo.packageName;
   if(!seen.add(pkg))continue;
   JSONObject o=new JSONObject();o.put("id","pkg:"+pkg);o.put("label",m[0]);o.put("pkg",pkg);o.put("color",m[1]);a.put(o);
  }}catch(Exception e){}
  // v7.30: Split TV always in the dock, installed or not.
  try{JSONObject o=new JSONObject();o.put("id","pkg:gr.vas.splittv");o.put("label","Split TV");o.put("pkg","gr.vas.splittv");o.put("color","#102A56");a.put(o);}catch(Exception e){}
  return a;
 }
 // Keep only dock entries whose app is installed right now.
 // Old url: shortcuts (pre-v3.1) are converted to the installed app
 // or dropped entirely when that app is not on the device.
 JSONArray sanitizeDock(JSONArray a){
  JSONArray n=new JSONArray();Set<String> seen=new HashSet<>();
  Set<String> installedPkgs=new HashSet<>();
  for(ResolveInfo ri:installedApps())installedPkgs.add(ri.activityInfo.packageName);
  for(int i=0;i<a.length();i++){
   try{
    JSONObject o=a.getJSONObject(i);
    String pkg=o.optString("pkg","");
    if(pkg.isEmpty()){
     String id=o.optString("id","");
     if(id.startsWith("pkg:"))pkg=id.substring(4);
     else{
      ResolveInfo ri=findInstalledFor(o.optString("label",id));
      if(ri==null)continue;
      pkg=ri.activityInfo.packageName;
     }
    }
    if(!installedPkgs.contains(pkg)&&!pkg.equals("gr.vas.splittv"))continue;
    if(!seen.add(pkg))continue;
    JSONObject m=new JSONObject();
    m.put("id","pkg:"+pkg);
    m.put("label",o.optString("label",pkg));
    m.put("pkg",pkg);
    m.put("color",o.optString("color","#265CB4"));
    n.put(m);
   }catch(Exception e){}
  }
  return n;
 }
 JSONArray loadDock(){
  String raw=sp.getString("dock",null);
  if(raw!=null){
   try{
    JSONArray a=new JSONArray(raw);
    JSONArray n=sanitizeDock(a);
    if(sp.getInt("dockver",0)<32){
     // v7.30 one-time: put Split TV in the dock; if the user
     // removes it later it stays removed (dockver is already 32).
     boolean has=false;
     for(int i=0;i<n.length();i++){try{if(n.getJSONObject(i).optString("pkg","").equals("gr.vas.splittv"))has=true;}catch(Exception e){}}
     if(!has){JSONObject o=new JSONObject();o.put("id","pkg:gr.vas.splittv");o.put("label","Split TV");o.put("pkg","gr.vas.splittv");o.put("color","#102A56");n.put(o);}
    }
    if(sp.getInt("dockver",0)<32||!n.toString().equals(raw))
     sp.edit().putInt("dockver",32).putString("dock",n.toString()).apply();
    return n;
   }catch(Exception e){}
  }
  JSONArray d=defaultDock();
  sp.edit().putInt("dockver",32).putString("dock",d.toString()).apply();
  return d;
 }
 void saveDock(JSONArray a){sp.edit().putString("dock",a.toString()).apply();}
 void launchPkg(String p){
  // v4.7: adding an app must ADD it, never launch it. A stray OK
  // right after the add dialog closes is ignored for 2 seconds.
  if(System.currentTimeMillis()<suppressLaunchUntil)return;
  Intent i=getPackageManager().getLeanbackLaunchIntentForPackage(p);if(i==null)i=getPackageManager().getLaunchIntentForPackage(p);
  if(i!=null){stopRadio();if(mmPlaying)mmStop();startActivity(i);}else if(p.equals("gr.vas.splittv"))Toast.makeText(this,"Η Split TV δεν είναι εγκατεστημένη",Toast.LENGTH_LONG).show();else Toast.makeText(this,"Η εφαρμογή δεν ανοίγει",Toast.LENGTH_SHORT).show();}
 void renderDock(final int focusIdx){
  if(dockView==null)return;
  dockView.removeAllViews();
  JSONArray a=loadDock();
  for(int i=0;i<a.length();i++){
   try{
    final JSONObject o=a.getJSONObject(i);final String id=o.getString("id");
    String label=o.optString("label",id);
    int color;try{color=Color.parseColor(o.optString("color","#265CB4"));}catch(Exception e){color=Color.rgb(38,92,180);}
    boolean moving=id.equals(moveId);
    ResolveInfo found=null;Drawable icon=null;String launchPackage=o.optString("pkg","");
    if(!launchPackage.isEmpty()){
     try{icon=getPackageManager().getApplicationIcon(launchPackage);}catch(Exception e){}
     if(icon==null&&launchPackage.equals("gr.vas.splittv"))icon=splitTvIcon();
    }else{
     found=findInstalledFor(label);
     if(found!=null){launchPackage=found.activityInfo.packageName;icon=realIcon(found);}
    }
    final String lp=launchPackage;
    View b=dockTile((moving?"⇄ ":"")+label,color,icon,realBanner(launchPackage),launchPackage,v->{
      if(moveId!=null){moveId=null;renderDock(indexOfDock(id));Toast.makeText(this,"Η σειρά αποθηκεύτηκε",Toast.LENGTH_SHORT).show();return;}
      if(!lp.isEmpty())launchPkg(lp);else openUrl(o.optString("url"));
    });
    b.setTag("dock:"+id);
    if(moving){b.setScaleX(1.12f);b.setScaleY(1.12f);}
    final String dockLabel=label;
    b.setOnLongClickListener(v->{dockMenu(id,dockLabel);return true;});
    dockView.addView(b);
   }catch(Exception e){}
  }
  View addTile=dockTile("＋ Προσθήκη",Color.rgb(14,138,74),null,v->{
    if(moveId!=null){int i=indexOfDock(moveId);moveId=null;renderDock(i);Toast.makeText(this,"Η σειρά αποθηκεύτηκε",Toast.LENGTH_SHORT).show();return;}
    addToDockDialog();
  });
  addTile.setTag("dockadd");dockView.addView(addTile);
  View appsTile=dockTile("▦ Εφαρμογές",Color.rgb(38,92,180),null,v->appsDialog());
  appsTile.setTag("dockapps");dockView.addView(appsTile);
  int fi=focusIdx;
  if(fi>=0&&fi<dockView.getChildCount()){
   final View f=dockView.getChildAt(fi);
   dockView.postDelayed(()->{f.requestFocus();if(dockScroll!=null)dockScroll.smoothScrollTo(Math.max(0,f.getLeft()-120),0);},170);
  }
 }
 String dockLabel(String id){
  JSONArray a=loadDock();
  for(int i=0;i<a.length();i++){try{JSONObject o=a.getJSONObject(i);if(o.getString("id").equals(id))return o.optString("label",id);}catch(Exception e){}}
  return id;
 }
 void dockMenu(final String id,String label){
  showList(label,new String[]{"⇄ Μετακίνηση (Move)","✕ Αφαίρεση (Remove)","＋ Προσθήκη εφαρμογής"},w->{
   if(w==0){
    moveWidgetId=null;moveId=id;renderDock(indexOfDock(id));
    Toast.makeText(this,"Μετακίνηση: ◀ ▶ για θέση · OK για τέλος/αποθήκευση",Toast.LENGTH_LONG).show();
   }else if(w==1)removeDockItem(id);
   else addToDockDialog();
  });
 }
 int indexOfDock(String id){JSONArray a=loadDock();for(int i=0;i<a.length();i++){try{if(a.getJSONObject(i).getString("id").equals(id))return i;}catch(Exception e){}}return 0;}
 void moveDock(int dir){
  if(moveId==null)return;
  JSONArray a=loadDock();int i=indexOfDock(moveId);int j=i+dir;
  if(j<0||j>=a.length())return;
  try{Object x=a.get(i);a.put(i,a.get(j));a.put(j,x);}catch(Exception e){return;}
  saveDock(a);renderDock(j);
 }
 void removeDockItem(String id){
  JSONArray a=loadDock();JSONArray n=new JSONArray();
  for(int i=0;i<a.length();i++){try{JSONObject o=a.getJSONObject(i);if(!o.getString("id").equals(id))n.put(o);}catch(Exception e){}}
  saveDock(n);if(id.equals(moveId))moveId=null;renderDock(0);
  Toast.makeText(this,"Αφαιρέθηκε από τη μπάρα",Toast.LENGTH_SHORT).show();
 }

 // v3.3: explicit D-pad row navigation. Android's geometric focus
 // search jumped from the dock into the widgets row on ◀ ▶ (next
 // tile partly off-screen in the HorizontalScrollView). Now ◀ ▶
 // always stay inside the current row; only ▲ ▼ switch rows.
 View rowChildAt(LinearLayout row,int i){
  if(row==null||row.getChildCount()==0)return null;
  return row.getChildAt(Math.max(0,Math.min(i,row.getChildCount()-1)));
 }
 void focusRowChild(LinearLayout row,HorizontalScrollView sc,int i){
  final View f=rowChildAt(row,i);if(f==null)return;
  f.requestFocus();
  if(sc!=null)sc.post(()->sc.smoothScrollTo(Math.max(0,f.getLeft()-dp(70)),0));
 }
 int nearestInRow(LinearLayout row,View from){
  if(row==null||row.getChildCount()==0)return 0;
  if(from==null||from.getParent()!=row&&!(from.getParent() instanceof ViewGroup))return 0;
  int[] loc=new int[2];from.getLocationOnScreen(loc);
  int cx=loc[0]+from.getWidth()/2;int best=0;long bd=Long.MAX_VALUE;
  for(int i=0;i<row.getChildCount();i++){
   View c=row.getChildAt(i);int[] cl=new int[2];c.getLocationOnScreen(cl);
   long d=Math.abs((long)(cl[0]+c.getWidth()/2)-cx);
   if(d<bd){bd=d;best=i;}
  }
  return best;
 }
 View findTaggedIn(View v,String tag){
  if(tag.equals(v.getTag()))return v;
  if(v instanceof ViewGroup){ViewGroup g=(ViewGroup)v;
   for(int i=0;i<g.getChildCount();i++){
    View r=findTaggedIn(g.getChildAt(i),tag);if(r!=null)return r;}}
  return null;
 }
 View findTagged(View from,String tag){
  View root=from.getRootView();
  java.util.ArrayDeque<View> q=new java.util.ArrayDeque<>();q.add(root);
  while(!q.isEmpty()){View v=q.poll();if(tag.equals(v.getTag()))return v;
   if(v instanceof ViewGroup){ViewGroup g=(ViewGroup)v;for(int i=0;i<g.getChildCount();i++)q.add(g.getChildAt(i));}}
  return null;
 }
 View findTaggedPrefix(View from,String prefix){
  View root=from.getRootView();
  java.util.ArrayDeque<View> q=new java.util.ArrayDeque<>();q.add(root);
  while(!q.isEmpty()){View v=q.poll();
   if(v.getTag() instanceof String&&((String)v.getTag()).startsWith(prefix))return v;
   if(v instanceof ViewGroup){ViewGroup g=(ViewGroup)v;for(int i=0;i<g.getChildCount();i++)q.add(g.getChildAt(i));}}
  return null;
 }
 boolean handleRowNav(int code){
  View f=getCurrentFocus();if(f==null)return false;
  Object tag=f.getTag();if(!(tag instanceof String))return false;
  String t=(String)tag;
  boolean inDock=t.startsWith("dock:")||t.equals("dockadd")||t.equals("dockapps");
  boolean inWidgets=t.startsWith("widget:")||t.equals("widgetadd");
  boolean inGear=t.equals("gear");
  boolean inBc=t.equals("broadcasts")||t.startsWith("homebig:");
  boolean inSmall=t.startsWith("homesmall:");
  boolean inRadio=t.startsWith("radio:");
  boolean inPod=t.startsWith("pod:");
  if(!inDock&&!inWidgets&&!inGear&&!inBc&&!inSmall&&!inRadio&&!inPod)return false;
  if(inPod){
   if(code==KeyEvent.KEYCODE_DPAD_LEFT||code==KeyEvent.KEYCODE_DPAD_RIGHT){
    View other=findTagged(f,t.equals("pod:pause")?"pod:list":"pod:pause");
    if(other!=null)other.requestFocus();
    return true;
   }
   if(code==KeyEvent.KEYCODE_DPAD_DOWN){
    focusRowChild(dockView,dockScroll,nearestInRow(dockView,f));return true;}
   if(code==KeyEvent.KEYCODE_DPAD_UP){
    View card=findTagged(f,"widget:podcast");
    if(card!=null)card.requestFocus();return true;}
   return true;
  }
  if(code==KeyEvent.KEYCODE_DPAD_LEFT||code==KeyEvent.KEYCODE_DPAD_RIGHT){
   int dir=code==KeyEvent.KEYCODE_DPAD_LEFT?-1:1;
   if(inRadio){
    // v7.65: left from the first radio control -> big panel;
    // between play and all-options move normally.
    ViewGroup par=(ViewGroup)f.getParent();int i=par.indexOfChild(f);
    for(int j=i+dir;j>=0&&j<par.getChildCount();j+=dir){
     View c=par.getChildAt(j);
     if(c.getVisibility()==View.VISIBLE&&c.getTag() instanceof String&&((String)c.getTag()).startsWith("radio:")){c.requestFocus();return true;}
    }
    if(dir<0){View bc=findTagged(f,"broadcasts");
     if(bc==null)bc=findTaggedPrefix(f,"homebig:");
     if(bc!=null)bc.requestFocus();}
    return true;
   }
   if(inBc&&dir>0){ // big -> small (radio play, else small panel)
    View rb=findTagged(f,"radio:play");
    if(rb!=null&&smallAddon().equals("radio")){rb.requestFocus();return true;}
    View sm=findTaggedPrefix(f,"homesmall:");
    if(sm!=null&&sm.isFocusable())sm.requestFocus();
    return true;}
   if(inSmall&&dir<0){View bc=findTagged(f,"broadcasts");
    if(bc==null)bc=findTaggedPrefix(f,"homebig:");
    if(bc!=null)bc.requestFocus();return true;}
   if(inGear&&dir<0){View bc=findTagged(f,"broadcasts"); // v7.73 gear right edge: left -> big panel
    if(bc==null)bc=findTaggedPrefix(f,"homebig:");
    if(bc!=null)bc.requestFocus();return true;}
   if(inGear||inBc||inSmall)return true; // edge: stay
   LinearLayout row=inDock?dockView:widgetRow;
   HorizontalScrollView sc=inDock?dockScroll:widgetScroll;
   int i=row.indexOfChild(f);
   if(i<0)return true;
   int j=i+dir;
   if(j<0||j>=row.getChildCount())return true; // edge: stay, no wrap/jump
   focusRowChild(row,sc,j);return true;
  }
  if(code==KeyEvent.KEYCODE_DPAD_UP){
   if(inRadio||inSmall){View gr=findTagged(f,"gear");if(gr!=null)gr.requestFocus();return true;}
   if(inDock){focusRowChild(widgetRow,widgetScroll,nearestInRow(widgetRow,f));return true;}
   if(inWidgets){
    // v7.65: up from addon bar: left half -> big panel,
    // right half -> small panel/radio.
    int[] loc=new int[2];f.getLocationOnScreen(loc);
    int sw=getResources().getDisplayMetrics().widthPixels;
    if(loc[0]+f.getWidth()/2>sw*0.58){
     View rb=findTagged(f,"radio:play");
     if(rb!=null&&smallAddon().equals("radio")){rb.requestFocus();return true;}
     View sm=findTaggedPrefix(f,"homesmall:");
     if(sm!=null&&sm.isFocusable()){sm.requestFocus();return true;}}
    View bc=findTagged(f,"broadcasts");
    if(bc==null)bc=findTaggedPrefix(f,"homebig:");
    if(bc!=null)bc.requestFocus();
    return true;
   }
   if(inBc){
    View gr=findTagged(f,"gear");if(gr!=null)gr.requestFocus();
    return true;
   }
   return true; // gear: stay
  }
  if(code==KeyEvent.KEYCODE_DPAD_DOWN){
   if(inRadio||inSmall){focusRowChild(widgetRow,widgetScroll,nearestInRow(widgetRow,f));return true;}
   if(inWidgets){focusRowChild(dockView,dockScroll,nearestInRow(dockView,f));return true;}
   if(inBc){ // v7.65: big down -> our addon bar (not radio)
    focusRowChild(widgetRow,widgetScroll,nearestInRow(widgetRow,f));return true;}
   if(inGear){ // v7.73 settings right edge: down -> small/radio below it
    View rb=findTagged(f,"radio:play");
    if(rb!=null&&smallAddon().equals("radio")){rb.requestFocus();return true;}
    View sm=findTaggedPrefix(f,"homesmall:");
    if(sm!=null&&sm.isFocusable()){sm.requestFocus();return true;}
    View bc=findTagged(f,"broadcasts");
    if(bc!=null){bc.requestFocus();return true;}
    focusRowChild(widgetRow,widgetScroll,widgetRow.getChildCount()-1);return true;}
   return true; // dock is bottom row: stay
  }
  return false;
 }
 public boolean dispatchTouchEvent(MotionEvent e){
  if(saverOn){if(e.getAction()==MotionEvent.ACTION_DOWN)hideSaver(true);return true;}
  if(e.getAction()==MotionEvent.ACTION_DOWN)pokeSaver();
  return super.dispatchTouchEvent(e);
 }
 public boolean dispatchKeyEvent(KeyEvent e){
  int code=e.getKeyCode();
  if(saverOn){ // any key exits, consumed so nothing clicks through
   if(e.getAction()==KeyEvent.ACTION_DOWN)hideSaver(true);
   return true;
  }
  if(e.getAction()==KeyEvent.ACTION_DOWN){lastKeyAt=System.currentTimeMillis();pokeSaver();}
  // v3.4: handle Move keys here, before the HorizontalScrollView
  // swallows DPAD left/right for scrolling. That was why widget
  // Move appeared to do nothing: onKeyDown never got the keys.
  if(moveWidgetId!=null||moveId!=null){
   if(code==KeyEvent.KEYCODE_DPAD_LEFT||code==KeyEvent.KEYCODE_DPAD_RIGHT){
    if(e.getAction()==KeyEvent.ACTION_DOWN){
     int dir=code==KeyEvent.KEYCODE_DPAD_LEFT?-1:1;
     if(moveWidgetId!=null)moveWidget(dir);else moveDock(dir);
    }
    return true;
   }
   if(code==KeyEvent.KEYCODE_DPAD_UP||code==KeyEvent.KEYCODE_DPAD_DOWN)return true;
   if(code==KeyEvent.KEYCODE_DPAD_CENTER||code==KeyEvent.KEYCODE_ENTER){
    // consume down AND up so the click does not open the widget/app
    if(e.getAction()==KeyEvent.ACTION_UP){
     if(moveWidgetId!=null)stopWidgetMove();
     else{int i=indexOfDock(moveId);moveId=null;renderDock(i);Toast.makeText(this,"Η σειρά αποθηκεύτηκε",Toast.LENGTH_SHORT).show();}
    }
    return true;
   }
   if(code==KeyEvent.KEYCODE_BACK){
    if(e.getAction()==KeyEvent.ACTION_DOWN){
     if(moveWidgetId!=null)stopWidgetMove();
     else{int i=indexOfDock(moveId);moveId=null;renderDock(i);Toast.makeText(this,"Η σειρά αποθηκεύτηκε",Toast.LENGTH_SHORT).show();}
    }
    return true;
   }
   if((code==KeyEvent.KEYCODE_DEL||code==KeyEvent.KEYCODE_FORWARD_DEL)&&moveId!=null){
    if(e.getAction()==KeyEvent.ACTION_DOWN)removeDockItem(moveId);
    return true;
   }
  }
  if(code==KeyEvent.KEYCODE_MENU){
   if(e.getAction()==KeyEvent.ACTION_DOWN)settingsDialog();
   return true;
  }
  if(code==KeyEvent.KEYCODE_DPAD_CENTER||code==KeyEvent.KEYCODE_ENTER){
   View gf=getCurrentFocus();
   if(gf!=null&&"gear".equals(gf.getTag())){
    if(e.getAction()==KeyEvent.ACTION_UP)settingsDialog();
    return true;
   }
   if(e.getAction()==KeyEvent.ACTION_DOWN){
    if(e.getRepeatCount()==0){okDownAt=System.currentTimeMillis();okLongFired=false;}
    else if(moveId==null&&moveWidgetId==null&&!okLongFired&&System.currentTimeMillis()-okDownAt>=550){
     View f=getCurrentFocus();
     if(f!=null&&f.getTag() instanceof String){
      String tag=(String)f.getTag();
      if(tag.startsWith("dock:")){okLongFired=true;String id=tag.substring(5);dockMenu(id,dockLabel(id));return true;}
      if(tag.startsWith("widget:")){okLongFired=true;widgetMenu(tag.substring(7));return true;}
     }
    }
    if(okLongFired)return true;
   }else if(e.getAction()==KeyEvent.ACTION_UP&&okLongFired){okLongFired=false;return true;}
  }
  if(e.getAction()==KeyEvent.ACTION_DOWN&&moveId==null&&moveWidgetId==null&&
     (code==KeyEvent.KEYCODE_DPAD_LEFT||code==KeyEvent.KEYCODE_DPAD_RIGHT||
      code==KeyEvent.KEYCODE_DPAD_UP||code==KeyEvent.KEYCODE_DPAD_DOWN)){
   if(handleRowNav(code))return true;
  }
  return super.dispatchKeyEvent(e);
 }
 public boolean onKeyDown(int code,KeyEvent e){
  if(moveWidgetId!=null){
   if(code==KeyEvent.KEYCODE_DPAD_LEFT){moveWidget(-1);return true;}
   if(code==KeyEvent.KEYCODE_DPAD_RIGHT){moveWidget(1);return true;}
   if(code==KeyEvent.KEYCODE_DPAD_CENTER||code==KeyEvent.KEYCODE_ENTER||code==KeyEvent.KEYCODE_BACK){stopWidgetMove();return true;}
  }
  if(moveId!=null){
   if(code==KeyEvent.KEYCODE_DPAD_LEFT){moveDock(-1);return true;}
   if(code==KeyEvent.KEYCODE_DPAD_RIGHT){moveDock(1);return true;}
   if(code==KeyEvent.KEYCODE_DPAD_CENTER||code==KeyEvent.KEYCODE_ENTER||code==KeyEvent.KEYCODE_BACK){
    int i=indexOfDock(moveId);moveId=null;renderDock(i);Toast.makeText(this,"Η σειρά αποθηκεύτηκε",Toast.LENGTH_SHORT).show();return true;}
   if(code==KeyEvent.KEYCODE_DEL||code==KeyEvent.KEYCODE_FORWARD_DEL){removeDockItem(moveId);return true;}
  }
  return super.onKeyDown(code,e);
 }
 List<ResolveInfo> installedApps(){
  if(appsCache!=null)return appsCache;
  Intent q=new Intent(Intent.ACTION_MAIN);q.addCategory(Intent.CATEGORY_LEANBACK_LAUNCHER);
  List<ResolveInfo> list=new ArrayList<>(getPackageManager().queryIntentActivities(q,0));
  Intent q2=new Intent(Intent.ACTION_MAIN);q2.addCategory(Intent.CATEGORY_LAUNCHER);
  for(ResolveInfo ri:getPackageManager().queryIntentActivities(q2,0)){boolean dup=false;for(ResolveInfo x:list)if(x.activityInfo.packageName.equals(ri.activityInfo.packageName))dup=true;if(!dup)list.add(ri);}
  List<ResolveInfo> apps=new ArrayList<>();for(ResolveInfo ri:list)if(!ri.activityInfo.packageName.equals(getPackageName()))apps.add(ri);
  Collections.sort(apps,(a,b)->a.loadLabel(getPackageManager()).toString().compareToIgnoreCase(b.loadLabel(getPackageManager()).toString()));
  appsCache=apps;return apps;
 }
 void addToDockDialog(){
  appsCache=null;
  JSONArray dock=loadDock();Set<String> have=new HashSet<>();
  for(int i=0;i<dock.length();i++){try{have.add(dock.getJSONObject(i).getString("id"));}catch(Exception e){}}
  List<ResolveInfo> cand=new ArrayList<>();
  for(ResolveInfo ri:installedApps())if(!have.contains("pkg:"+ri.activityInfo.packageName))cand.add(ri);
  if(cand.isEmpty()){Toast.makeText(this,"Όλες οι εφαρμογές είναι ήδη στη μπάρα",Toast.LENGTH_SHORT).show();return;}
  String[] names=new String[cand.size()];for(int i=0;i<cand.size();i++)names[i]=cand.get(i).loadLabel(getPackageManager()).toString();
  showList("Προσθήκη στη μπάρα — OK προσθέτει, δεν ανοίγει",names,w->{
   ResolveInfo ri=cand.get(w);String pkg=ri.activityInfo.packageName;
   int[] palette={0xFF265CB4,0xFF0E8A4A,0xFFB3122E,0xFF6C1BD1,0xFF0877C9,0xFFF2A007,0xFF00A6A6};
   int c=palette[Math.abs(pkg.hashCode())%palette.length];
   try{JSONObject o=new JSONObject();o.put("id","pkg:"+pkg);o.put("label",names[w]);o.put("pkg",pkg);o.put("color",String.format("#%06X",c&0xFFFFFF));
    JSONArray a=loadDock();a.put(o);saveDock(a);
    suppressLaunchUntil=System.currentTimeMillis()+2000;
    // Focus the ＋ tile, not the newly added app, so the same OK
    // press cannot fall through and launch the app just added.
    renderDock(a.length());
    Toast.makeText(this,"Προστέθηκε στη μπάρα: "+names[w]+" — δεν άνοιξε. Παρατεταμένο OK για Move/Remove",Toast.LENGTH_LONG).show();
   }catch(Exception e){}
  });
 }
 void removeFromDockDialog(){
  JSONArray a=loadDock();if(a.length()==0)return;
  String[] names=new String[a.length()];String[] ids=new String[a.length()];
  for(int i=0;i<a.length();i++){try{JSONObject o=a.getJSONObject(i);names[i]=o.optString("label",o.getString("id"));ids[i]=o.getString("id");}catch(Exception e){names[i]="?";ids[i]="";}}
  showList("Αφαίρεση από τη μπάρα",names,w->removeDockItem(ids[w]));
 }

 String currentHomePkg(){
  try{Intent h=new Intent(Intent.ACTION_MAIN);h.addCategory(Intent.CATEGORY_HOME);
   ResolveInfo ri=getPackageManager().resolveActivity(h,PackageManager.MATCH_DEFAULT_ONLY);
   if(ri!=null&&ri.activityInfo!=null)return ri.activityInfo.packageName;}catch(Exception e){}
  return "";
 }
 boolean isDefaultHome(){
  if(getPackageName().equals(currentHomePkg()))return true;
  try{if(Build.VERSION.SDK_INT>=29){android.app.role.RoleManager rm=(android.app.role.RoleManager)getSystemService(android.app.role.RoleManager.class);
   return rm!=null&&rm.isRoleHeld(android.app.role.RoleManager.ROLE_HOME);}}catch(Exception e){}
  return false;
 }
 // v4.8 Mi Box: RoleManager HOME request alone often does nothing
 // on Android TV. Give a real flow: role request if available,
 // HOME chooser, and clear-defaults of the current home app,
 // then Home button -> pick this launcher -> Always.
 void requestHome(){
  if(isDefaultHome()){Toast.makeText(this,"Είμαι ήδη η αρχική οθόνη ✓ Πατήστε Home για δοκιμή",Toast.LENGTH_LONG).show();return;}
  String cur=currentHomePkg();
  String[] opts={"🏠 Επιλογή αρχικής οθόνης τώρα",
   "🧹 Εκκαθάριση προεπιλογής τρέχουσας αρχικής"+(cur.isEmpty()?"":" ("+cur+")"),
   "⚙ Ρυθμίσεις συσκευής (Android TV)"};
  showList("Κάνε με αρχική οθόνη — Mi Box",opts,w->{
   if(w==0){
    try{
     if(Build.VERSION.SDK_INT>=29){
      android.app.role.RoleManager rm=(android.app.role.RoleManager)getSystemService(android.app.role.RoleManager.class);
      if(rm!=null&&rm.isRoleAvailable(android.app.role.RoleManager.ROLE_HOME)){
       startActivityForResult(rm.createRequestRoleIntent(android.app.role.RoleManager.ROLE_HOME),77);return;
      }
     }
    }catch(Exception e){}
    try{Intent h=new Intent(Intent.ACTION_MAIN);h.addCategory(Intent.CATEGORY_HOME);
     startActivity(Intent.createChooser(h,"Διαλέξτε αρχική οθόνη — Ελληνικός TV Launcher"));
     Toast.makeText(this,"Διαλέξτε Ελληνικός TV Launcher → Πάντα",Toast.LENGTH_LONG).show();return;
    }catch(Exception e){}
    Toast.makeText(this,"Δεν άνοιξε επιλογή. Δοκιμάστε Εκκαθάριση προεπιλογής.",Toast.LENGTH_LONG).show();
   }else if(w==1){
    String pkg2=currentHomePkg();
    if(pkg2.isEmpty()||pkg2.equals(getPackageName())){Toast.makeText(this,"Δεν βρέθηκε άλλη αρχική οθόνη",Toast.LENGTH_LONG).show();return;}
    try{Intent i=new Intent(android.provider.Settings.ACTION_APPLICATION_DETAILS_SETTINGS,
      Uri.parse("package:"+pkg2));i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);startActivity(i);
     Toast.makeText(this,"Εκκαθάριση προεπιλογών → μετά Home → Ελληνικός TV Launcher → Πάντα",Toast.LENGTH_LONG).show();
    }catch(Exception e){openDeviceSettings();}
   }else openDeviceSettings();
  });
 }
 protected void onActivityResult(int req,int res,Intent data){super.onActivityResult(req,res,data);
  if(req==77){
   boolean held=false;
   try{if(Build.VERSION.SDK_INT>=29){android.app.role.RoleManager rm=(android.app.role.RoleManager)getSystemService(android.app.role.RoleManager.class);held=rm!=null&&rm.isRoleHeld(android.app.role.RoleManager.ROLE_HOME);}}catch(Exception e){}
   if(held||isDefaultHome())Toast.makeText(this,"Έγινε! Είμαι η αρχική οθόνη ✓",Toast.LENGTH_LONG).show();
   else{Toast.makeText(this,"Δεν ορίστηκα ακόμα — δοκιμάστε Εκκαθάριση προεπιλογής",Toast.LENGTH_LONG).show();requestHome();}
  }else if(req==79){
   String name=(res==RESULT_OK&&data!=null)?data.getStringExtra(AccountManager.KEY_ACCOUNT_NAME):null;
   if(name!=null)googleChosen(name);else fallbackGoogleAccounts();
  }else if(req==81){
   if(res==RESULT_OK&&data!=null&&data.getData()!=null)saveCustomWall(data.getData());
  }else if(req==80){
   Toast.makeText(this,"Άδεια Gmail ενημερώθηκε",Toast.LENGTH_SHORT).show();loadAll();
  }
 }

 void appsDialog(){
  Intent q=new Intent(Intent.ACTION_MAIN);q.addCategory(Intent.CATEGORY_LEANBACK_LAUNCHER);
  List<ResolveInfo> list=new ArrayList<>(getPackageManager().queryIntentActivities(q,0));
  Intent q2=new Intent(Intent.ACTION_MAIN);q2.addCategory(Intent.CATEGORY_LAUNCHER);
  for(ResolveInfo ri:getPackageManager().queryIntentActivities(q2,0)){boolean dup=false;for(ResolveInfo x:list)if(x.activityInfo.packageName.equals(ri.activityInfo.packageName))dup=true;if(!dup)list.add(ri);}
  List<ResolveInfo> apps=new ArrayList<>();for(ResolveInfo ri:list)if(!ri.activityInfo.packageName.equals(getPackageName()))apps.add(ri);
  Collections.sort(apps,(a,b)->a.loadLabel(getPackageManager()).toString().compareToIgnoreCase(b.loadLabel(getPackageManager()).toString()));
  String[] names=new String[apps.size()];for(int i=0;i<apps.size();i++)names[i]=apps.get(i).loadLabel(getPackageManager()).toString();
  showList("Εφαρμογές",names,w->{String p=apps.get(w).activityInfo.packageName;
   Intent i=getPackageManager().getLeanbackLaunchIntentForPackage(p);if(i==null)i=getPackageManager().getLaunchIntentForPackage(p);
   if(i!=null)startActivity(i);});
 }
 void openDeviceSettings(){
  String[][] comps={{"com.android.tv.settings","com.android.tv.settings.MainSettings"},
   {"com.google.android.tv.settings","com.google.android.tv.settings.MainSettings"},
   {"com.android.settings","com.android.settings.Settings"}};
  for(String[] c:comps){try{Intent i=new Intent();i.setComponent(new ComponentName(c[0],c[1]));i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);startActivity(i);return;}catch(Exception e){}}
  try{startActivity(new Intent(android.provider.Settings.ACTION_SETTINGS));}
  catch(Exception e){Toast.makeText(this,"Δεν άνοιξαν οι Ρυθμίσεις συσκευής",Toast.LENGTH_LONG).show();}
 }

 // ================= v6.6 Library + Radio =================
 Button radioBtn(String txt,String tag,View.OnClickListener cb){
  Button b=new Button(this);b.setText(txt);b.setTextSize(17);b.setAllCaps(false);
  b.setTextColor(Color.WHITE);b.setBackground(glass(false));
  b.setPadding(0,0,0,0);b.setMinWidth(0);b.setMinimumWidth(0);b.setMinHeight(0);b.setMinimumHeight(0);
  b.setTag(tag);b.setOnClickListener(cb);
  focusFx(b,()->b.setBackground(glass(b.isFocused())),1.1f);
  return b;
 }
 // provider: label keywords, packages, JustWatch short names
 String[][] providers(){
  return new String[][]{
   {"Netflix","com.netflix.ninja,com.netflix.mediaclient","nfx"},
   {"Disney+","com.disney.disneyplus,com.disney.disneyplus.de","dnp"},
   {"Prime Video","com.amazon.amazonvideo.livingroom,com.amazon.avod.thirdpartyclient,com.amazon.avod","amp,prv"},
   {"Max","com.wbd.stream,com.hbo.hbonow,com.hbo.hbogo","hbm,hoc"},
   {"Apple TV+","com.apple.atve.androidtv.appletv,com.apple.atve.sony.appletv","atp,ppe"},
   {"ERTFLIX","",""},
   {"Magenta TV","",""},
   {"COSMOTE TV","",""},
   {"EON","",""},
   {"ANT1+","",""},
   {"MEGA Play","",""},
   {"Alpha","",""},
   {"STAR","",""},
   {"ΣΚΑΪ","",""},
   {"OPEN","",""},
   {"YouTube","com.google.android.youtube.tv,com.google.android.youtube","ytr"},
  };
 }
 // v7.2 strict match for Greek services: label must BE the service
 // (exact/starts-with) or the package must contain its specific TV
 // token. Loose contains matched COSMOTE->Magenta app (same package,
 // duplicate card + wrong icon) and Alpha->file manager whose
 // package contains "alpha" (user photos 16/12).
 ResolveInfo findProviderApp(String label){
  String[] labelKeys,pkgKeys;
  if(label.equals("ERTFLIX")){labelKeys=new String[]{"ertflix","ερτφλιξ"};pkgKeys=new String[]{"ertflix"};}
  else if(label.equals("Magenta TV")){labelKeys=new String[]{"magentatv","magenta"};pkgKeys=new String[]{"magentatv"};}
  else if(label.equals("COSMOTE TV")){labelKeys=new String[]{"cosmotetv"};pkgKeys=new String[]{"cosmotetv"};}
  else if(label.equals("EON")){labelKeys=new String[]{"eon","eonnova","nova"};pkgKeys=new String[]{"eontv","novatv"};}
  else if(label.equals("ANT1+")){labelKeys=new String[]{"ant1","αντ1"};pkgKeys=new String[]{"ant1"};}
  else if(label.equals("MEGA Play")){labelKeys=new String[]{"megaplay","mega"};pkgKeys=new String[]{"megaplay","megatv"};}
  else if(label.equals("Alpha")){labelKeys=new String[]{"alphatv","alpha"};pkgKeys=new String[]{"alphatv"};}
  else if(label.equals("STAR")){labelKeys=new String[]{"startv","star"};pkgKeys=new String[]{"startv"};}
  else if(label.equals("ΣΚΑΪ")){labelKeys=new String[]{"skai","σκαϊ","σκαι"};pkgKeys=new String[]{"skaitv"};}
  else if(label.equals("OPEN")){labelKeys=new String[]{"opentv","open"};pkgKeys=new String[]{"opentv"};}
  else return null;
  for(ResolveInfo ri:installedApps()){
   String n=normApp(ri.loadLabel(getPackageManager()).toString());
   String pk=normApp(ri.activityInfo.packageName);
   for(String k:labelKeys)if(n.equals(k))return ri;
   for(String k:pkgKeys)if(pk.contains(k))return ri;
  }
  // second pass: label starts with the service name (e.g. "Alpha TV")
  for(ResolveInfo ri:installedApps()){
   String n=normApp(ri.loadLabel(getPackageManager()).toString());
   for(String k:labelKeys)if(k.length()>=4&&n.startsWith(k))return ri;
  }
  return null;
 }
 // returns rows {providerLabel, packageName, jwShorts} for INSTALLED only
 List<String[]> installedProviders(){
  List<String[]> out=new ArrayList<>();Set<String> seenPkg=new HashSet<>();
  for(String[] pr:providers()){
   String foundPkg=null;
   // known package actually present (even without leanback entry)
   if(!pr[1].isEmpty())for(String pk:pr[1].split(",")){
    try{getPackageManager().getPackageInfo(pk,0);foundPkg=pk;break;}catch(Exception e){}
   }
   if(foundPkg==null&&pr[2].isEmpty()){
    ResolveInfo ri=findProviderApp(pr[0]);
    if(ri!=null)foundPkg=ri.activityInfo.packageName;
   }
   if(foundPkg==null&&!pr[2].isEmpty()){
    String dockLabel=pr[0].equals("Netflix")?"NETFLIX":pr[0].equals("Max")?"HBO max"
      :pr[0].equals("Prime Video")?"prime video":pr[0];
    ResolveInfo ri=findInstalledFor(dockLabel);
    if(ri!=null)foundPkg=ri.activityInfo.packageName;
   }
   // one card per installed app: Magenta TV and COSMOTE TV are the
   // same app/package on the box - keep the first, drop the twin
   if(foundPkg!=null&&seenPkg.add(foundPkg))out.add(new String[]{pr[0],foundPkg,pr[2]});
  }
  return out;
 }
 String libWidgetBody(){
  if(libItems==null||libItems.isEmpty())
   return libProvCount>0?"Φόρτωση τίτλων… ("+libProvNames+")":"Φόρτωση…";
  StringBuilder sb=new StringBuilder();int shown=0;
  Set<String> seenT=new HashSet<>();
  for(String[] it:libItems){
   if(shown>=3)break;
   if(it.length>6&&!it[6].equals("APP")
    &&!seenT.add(normText(it[0])+"|"+it[6]+"|"+it[1]))continue;
   if(shown>0)sb.append("\n");
   sb.append(it[0]);shown++;
  }
  return sb.toString();
 }
 boolean libLoading=false;
 boolean libHasTitles(List<String[]> items){
  if(items==null)return false;
  for(String[] it:items)if(it.length>6&&!it[6].equals("APP"))return true;
  return false;
 }
 void saveLibCache(List<String[]> items){
  try{JSONArray a=new JSONArray();
   for(String[] it:items){JSONArray r=new JSONArray();for(String x:it)r.put(x==null?"":x);a.put(r);}
   sp.edit().putString("libCache76",a.toString())
     .putLong("libCache76At",System.currentTimeMillis()).apply();
  }catch(Exception e){}
 }
 List<String[]> loadLibCache(){
  List<String[]> out=new ArrayList<>();
  try{JSONArray a=new JSONArray(sp.getString("libCache76",sp.getString("libCache72","[]")));
   for(int i=0;i<a.length();i++){JSONArray r=a.getJSONArray(i);
    String[] it=new String[Math.max(9,r.length())];
    for(int j=0;j<it.length;j++)it[j]=j<r.length()?r.optString(j,""):"";
    out.add(it);}
  }catch(Exception e){}
  return out;
 }

 // v7.33 Christmas titles cache; v7.34 key per seasonal theme
 // (xmas keeps the v7.33 key so the 🎄 cache is not lost)
 String themeCacheKey(){return xmasSeason()?"libXmasCache738":"libThemeCache738_"+themeKey();}
 void saveXmasCache(List<String[]> items){
  try{JSONArray a=new JSONArray();
   for(String[] it:items){JSONArray r=new JSONArray();for(String x:it)r.put(x==null?"":x);a.put(r);}
   sp.edit().putString(themeCacheKey(),a.toString()).apply();
  }catch(Exception e){}
 }
 List<String[]> loadXmasCache(){
  List<String[]> out=new ArrayList<>();
  try{JSONArray a=new JSONArray(sp.getString(themeCacheKey(),"[]"));
   for(int i=0;i<a.length();i++){JSONArray r=a.getJSONArray(i);
    String[] it=new String[Math.max(9,r.length())];
    for(int j=0;j<it.length;j++)it[j]=j<r.length()?r.optString(j,""):"";
    if(!it[2].equals("YouTube"))out.add(it);}
  }catch(Exception e){}
  return out;
 }
 // v7.5 accent-insensitive normalisation for search/dedupe
 String normText(String x){
  if(x==null)return "";
  String n=java.text.Normalizer.normalize(x,java.text.Normalizer.Form.NFD)
   .replaceAll("\\p{M}","").toLowerCase(Locale.ROOT);
  return n.replace("ς","σ").trim();
 }
 Button filterChip(String label,boolean selected,boolean cursor){
  Button b=new Button(this);
  // v7.6: station count in very small letters, e.g. Μουσική (194)
  int cp=label.lastIndexOf(" (");
  if(cp>0&&label.endsWith(")")){
   android.text.SpannableString ss=new android.text.SpannableString(label);
   ss.setSpan(new android.text.style.RelativeSizeSpan(0.62f),cp,label.length(),0);
   b.setText(ss);
  }else b.setText(label);
  b.setTextSize(17);b.setAllCaps(false);
  b.setTextColor(panelFg());b.setPadding(dp(14),dp(6),dp(14),dp(6));
  b.setMinWidth(0);b.setMinimumWidth(0);b.setMinHeight(0);b.setMinimumHeight(0);
  b.setFocusable(false);b.setFocusableInTouchMode(false);
  GradientDrawable g=selected
   ?grad(new int[]{alpha(darken(accent(),8),235),alpha(darken(accent(),64),225)},22)
   :grad(new int[]{Color.argb(105,40,64,110),Color.argb(90,22,40,78)},22);
  g.setStroke(cursor?4:(selected?2:1),cursor?Color.WHITE:Color.argb(150,255,255,255));
  b.setBackground(g);b.setScaleX(cursor?1.06f:1f);b.setScaleY(cursor?1.06f:1f);
  return b;
 }
 void loadLibrary(){loadLibrary(false);}
 void loadLibrary(boolean force){
  if(libLoading||!sp.getBoolean("library66",true))return;
  // v7.2: titles are cached 3h. Reloading on every loadAll hit
  // JustWatch rate limits (429 seen live) and the empty reply then
  // overwrote good Netflix titles with APP-only cards (user photos:
  // only ERTFLIX/Magenta/COSMOTE/Alpha generic cards, no Netflix).
  if(libXmas.isEmpty()){List<String[]> cx=loadXmasCache();if(!cx.isEmpty())libXmas=cx;}
  if(!force&&libHasTitles(libItems)&&libHasTitles(libXmas)
     &&System.currentTimeMillis()-sp.getLong("libCache76At",0)<3L*3600*1000)return;
  libLoading=true;
  if(!libHasTitles(libItems)){List<String[]> c=loadLibCache();if(libHasTitles(c))libItems=c;}
  new Thread(()->{
   List<String[]> provs=installedProviders();
   List<String[]> titles=new ArrayList<>();
   List<String> shorts=new ArrayList<>();
   Map<String,String[]> byShort=new HashMap<>();
   StringBuilder pn=new StringBuilder();
   for(String[] pr:provs){if(pn.length()>0)pn.append(", ");pn.append(pr[0]);
    if(!pr[2].isEmpty())for(String sh:pr[2].split(",")){shorts.add(sh);byShort.put(sh,pr);}}
   List<String[]> xmas=new ArrayList<>();
   if(!shorts.isEmpty()){
    for(int attempt=0;attempt<3&&titles.isEmpty();attempt++){
     try{titles=justWatchTitles(shorts,byShort);}catch(Exception e){}
     if(titles.isEmpty()&&attempt<2)try{Thread.sleep(2500L*(attempt+1));}catch(Exception e){}
    }
    for(int attempt=0;attempt<3&&!libHasTitles(xmas);attempt++){try{xmas=justWatchXmas(provs);}catch(Exception e){}
    try{xmas.addAll(0,epgThemeTitles(provs));}catch(Exception e){} if(!libHasTitles(xmas)&&attempt<2)try{Thread.sleep(3000L*(attempt+1));}catch(Exception e){}}
   }
   // v7.32 Christmas channel cards (installed apps only);
   // v7.34: after 8/1 the same cards stay with general seasonal
   // themes instead of disappearing (user 19/12)
   if(!xmasSeason())for(String[] pr:provs){
    String ic=themeIcon(),sw=themeSeasonWord();
    if(pr[0].equals("Magenta TV"))xmas.add(0,new String[]{ic+" Magenta Cinema",themeLabel(),pr[0],pr[1],"","https://media.ladylike.gr/ldl-images/Untitled-Design-1-10.jpg","APP","Ταινίες και σειρές στο Magenta TV για "+sw+": πρεμιέρες, οικογενειακές και αγαπημένες ταινίες στα κανάλια Magenta Cinema, και On Demand μέσα στην εφαρμογή. Πατήστε το logo για να ανοίξει η εφαρμογή.",""});
    if(pr[0].equals("EON"))xmas.add(0,new String[]{ic+" Novacinema",themeLabel(),pr[0],pr[1],"","https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi5maCYYPzSm4oII1SQfNcN9pRiYps5zZXbN6AgumHXnTv2i-JBHOSpS99TDZuSz5ZpfqyJmM681BcEUmqLqiIrm8NNhVAdTM2OosflSmIs2rcZ6zvv0FPnC7fB33r6Q76RvrOrCEfMQdCk2YBDk2QADT9a_kIcdqnKQVvHiq1jeLlTT63H_9tEss3U_w9Q/s1600/OKLDJ261273B455JB05FYTBB2.jpg","APP","Ταινίες και σειρές στη Nova (Novacinema) για "+sw+": πρεμιέρες και κλασικές ταινίες στα κανάλια Novacinema, και On Demand με χιλιάδες τίτλους μέσα στην εφαρμογή. Πατήστε το logo για να ανοίξει η εφαρμογή.",""});
    if(pr[0].equals("ERTFLIX")){
     xmas.add(0,new String[]{ic+" ERTFLIX παιδικά",themeLabel(),pr[0],pr[1],"","https://znews.gr/wp-content/uploads/2026/12/xristougenna-ertflix.jpg","APP","Παιδικές ταινίες και σειρές στο ERTFLIX για "+sw+", δωρεάν για όλη την οικογένεια, όποτε θέλετε μέσα στην εφαρμογή. Πατήστε το logo για να ανοίξει η εφαρμογή.",""});
     xmas.add(0,new String[]{ic+" ERTFLIX ταινίες & σειρές",themeLabel(),pr[0],pr[1],"","https://znews.gr/wp-content/uploads/2026/12/xristougenna-ertflix.jpg","APP","Ταινίες και σειρές στο ERTFLIX για "+sw+", ελληνικές και ξένες, δωρεάν και On Demand μέσα στην εφαρμογή. Πατήστε το logo για να ανοίξει η εφαρμογή.",""});
    }
   }
   if(xmasSeason())for(String[] pr:provs){
    if(pr[0].equals("Magenta TV"))xmas.add(0,new String[]{"🎄 Magenta Cinema Christmas","έως 7/1",pr[0],pr[1],"","https://media.ladylike.gr/ldl-images/Untitled-Design-1-10.jpg","APP","Εορταστικό pop-up κανάλι του Magenta TV έως 7 Ιανουαρίου, με πάνω από 140 χριστουγεννιάτικες και οικογενειακές ταινίες: 4 προβολές την ημέρα και πρεμιέρα κάθε βράδυ στις 21:30. Πατήστε το logo για να ανοίξει η εφαρμογή.",""});
    if(pr[0].equals("EON"))xmas.add(0,new String[]{"🎄 Novacinema2 Christmas","έως 7/1",pr[0],pr[1],"","https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi5maCYYPzSm4oII1SQfNcN9pRiYps5zZXbN6AgumHXnTv2i-JBHOSpS99TDZuSz5ZpfqyJmM681BcEUmqLqiIrm8NNhVAdTM2OosflSmIs2rcZ6zvv0FPnC7fB33r6Q76RvrOrCEfMQdCk2YBDk2QADT9a_kIcdqnKQVvHiq1jeLlTT63H_9tEss3U_w9Q/s1600/OKLDJ261273B455JB05FYTBB2.jpg","APP","Η ζώνη Christmas του Novacinema2 έως 7 Ιανουαρίου: 38 ταινίες γεμάτες μαγεία, 3 κάθε μέρα από τις 18:00 — Amélie, La La Land, Ε.Τ., Paddington, Sleepless in Seattle και η τριλογία Now You See Me. Πατήστε το logo για να ανοίξει η εφαρμογή.",""});
    if(pr[0].equals("ERTFLIX")){
     xmas.add(0,new String[]{"🎄 ERTFLIX «Μαγικές Γιορτές»","έως 8/1",pr[0],pr[1],"","https://znews.gr/wp-content/uploads/2026/12/xristougenna-ertflix.jpg","APP","Παιδική εορταστική ζώνη του ERTFLIX έως 8 Ιανουαρίου, με χριστουγεννιάτικες ταινίες και σειρές για τους μικρούς φίλους, δωρεάν όποτε θέλετε. Πατήστε το logo για να ανοίξει η εφαρμογή.",""});
     xmas.add(0,new String[]{"🎄 ERTFLIX «Χριστούγεννα Μαζί»","έως 6/1",pr[0],pr[1],"","https://znews.gr/wp-content/uploads/2026/12/xristougenna-ertflix.jpg","APP","Περισσότερες από 30 εορταστικές ταινίες και αγαπημένες σειρές για όλη την οικογένεια στο ERTFLIX, έως 6 Ιανουαρίου, δωρεάν και On Demand. Πατήστε το logo για να ανοίξει η εφαρμογή.",""});
    }
   }
   xmas.removeIf(it->it[2].equals("YouTube"));
   if(!libHasTitles(xmas)&&libHasTitles(libXmas))xmas=new ArrayList<>(libXmas);
   if(libHasTitles(xmas))saveXmasCache(xmas);
   final List<String[]> finX=xmas;
   // source failed: keep previous/cached titles, never downgrade
   if(titles.isEmpty()&&libHasTitles(libItems))titles=new ArrayList<>(libItems);
   if(titles.isEmpty()){List<String[]> c=loadLibCache();if(libHasTitles(c))titles=c;}
   // keep only title rows here; APP cards are rebuilt fresh below so
   // stale/wrong provider cards from an old cache cannot survive
   List<String[]> items=new ArrayList<>();
   Set<String> provNames=new HashSet<>();for(String[] pr:provs)provNames.add(pr[0]);
   for(String[] it:titles)if(it.length>6&&!it[6].equals("APP")&&provNames.contains(it[2]))items.add(it);
   boolean freshTitles=!items.isEmpty();
   // Greek/local services without a JustWatch catalogue: one card
   // each, opens the installed app itself. Still installed-only.
   for(String[] pr:provs)if(pr[2].isEmpty()){
    String gp=pr[0].equals("Magenta TV")||pr[0].equals("COSMOTE TV")?"https://media.ladylike.gr/ldl-images/Untitled-Design-1-10.jpg"
     :pr[0].equals("EON")?"https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi5maCYYPzSm4oII1SQfNcN9pRiYps5zZXbN6AgumHXnTv2i-JBHOSpS99TDZuSz5ZpfqyJmM681BcEUmqLqiIrm8NNhVAdTM2OosflSmIs2rcZ6zvv0FPnC7fB33r6Q76RvrOrCEfMQdCk2YBDk2QADT9a_kIcdqnKQVvHiq1jeLlTT63H_9tEss3U_w9Q/s1600/OKLDJ261273B455JB05FYTBB2.jpg":pr[0].equals("ERTFLIX")?"https://znews.gr/wp-content/uploads/2026/12/xristougenna-ertflix.jpg":"";
    items.add(new String[]{"Νέες ταινίες & σειρές","",pr[0],pr[1],"",gp,"APP",
     "Ταινίες και σειρές μέσα στο "+pr[0]+": πρεμιέρες, αγαπημένες ταινίες και σειρές On Demand. Πατήστε το logo για να ανοίξει η εφαρμογή.",""});}
   if(freshTitles)saveLibCache(items);
   final List<String[]> fin=items;final int nprov=provs.size();final String names=pn.toString();final List<String[]> fprovs=provs;
   runOnUiThread(()->{libLoading=false;libItems=fin;if(!finX.isEmpty())libXmas=finX;libProvCount=nprov;libProvNames=names;libProviders=fprovs;
    if(wLibrary!=null)wLibrary.setText(libWidgetBody()); if(libPanelRebuild!=null)libPanelRebuild.run();});
  }).start();
 }

 // v7.34: εποχικό θέμα Βιβλιοθήκης όλο τον χρόνο. 🎄 Χριστούγεννα
 // 1/12-8/1 όπως πριν· μετά οι κάρτες καναλιών (Magenta/Nova/
 // ERTFLIX) μένουν με κανονικά θέματα ανά εποχή (user 19/12).
 String themeKey(){
  java.util.Calendar c=java.util.Calendar.getInstance();
  int m=c.get(java.util.Calendar.MONTH),d=c.get(java.util.Calendar.DAY_OF_MONTH);
  if(m==11||(m==0&&d<=8))return "xmas";
  if(m<=1)return "winter";
  if(m<=4)return "spring";
  if(m<=7)return "summer";
  return "autumn";
 }
 boolean xmasSeason(){return themeKey().equals("xmas");}
 String themeLabel(){
  String k=themeKey();
  if(k.equals("xmas"))return "🎄 Χριστούγεννα";
  if(k.equals("winter"))return "❄️ Χειμώνας";
  if(k.equals("spring"))return "🌸 Άνοιξη";
  if(k.equals("summer"))return "☀️ Καλοκαίρι";
  return "🍂 Φθινόπωρο";
 }
 String themeIcon(){return themeLabel().split(" ")[0];}
 String themeSeasonWord(){
  String k=themeKey();
  if(k.equals("winter"))return "τον χειμώνα";
  if(k.equals("spring"))return "την άνοιξη";
  if(k.equals("summer"))return "το καλοκαίρι";
  if(k.equals("autumn"))return "το φθινόπωρο";
  return "τις γιορτές";
 }
 String[] themeQueries(){
  String k=themeKey();
  if(k.equals("xmas"))return new String[]{"Christmas","Santa"};
  if(k.equals("winter"))return new String[]{"Winter","Snow"};
  if(k.equals("spring"))return new String[]{"Spring","Easter"};
  if(k.equals("summer"))return new String[]{"Summer","Beach"};
  return new String[]{"Autumn","Halloween"};
 }
 boolean isThemeTitle(String t,String ot){
  if(xmasSeason())return isXmasTitle(t,ot);
  String n=normText(t)+" "+normText(ot==null?"":ot);
  if(n.contains("springsteen"))return false; // not spring
  String k=themeKey();String[] ks;
  if(k.equals("winter"))ks=new String[]{"winter","snow","χειμων","χιον","frozen","παγετοσ"};
  else if(k.equals("spring"))ks=new String[]{"spring","easter","ανοιξ","πασχα","λουλουδ","flower","garden"};
  else if(k.equals("summer"))ks=new String[]{"summer","beach","καλοκαιρ","παραλια","διακοπεσ","vacation","θαλασσα","ocean"};
  else ks=new String[]{"autumn","halloween","φθινοπωρ","pumpkin","κολοκυθ","ghost","φαντασμα","spooky"};
  for(String w:ks)if(n.contains(normText(w)))return true;
  return false;
 }
 boolean isXmasTitle(String t,String ot){
  String n=normText(t)+" "+normText(ot==null?"":ot);
  for(String k:new String[]{"χριστουγενν","christmas","αγιοσ βασιλησ","αγιου βασιλη",
   "αγιοβασιλ","αι βασιλη","μονοσ στο σπιτι","home alone","santa claus","santa clause",
   "santa paws","santa buddies","secret santa","santa's workshop","ξωτικο","νοελ","noelle",
   "καλαντα","grinch","polar express","jingle","miracle on 34th","θαυμα στο μανχαταν",
   "θαυμα τησ 34","candy cane","ζαχαρωτα","merry","navidad","natale","φιλαρακια του αγιου",
   "αντρασ με τον σακο","man with the bag","χιονανθρωπ","snowman","reindeer","ταρανδ"})
   if(n.contains(normText(k)))return true;
  return false;
 }
 // v7.33: one query set PER provider. The old combined-packages
 // query returned a Netflix-dominated top-30, so Prime Video
 // festive titles never appeared (user screenshots 19/12: Prime
 // and YouTube 0 titles). YouTube is excluded from the festive
 // filter at the user's request. Matching uses the original
 // title too, because Greek titles often hide the theme
 // («Θαύμα στο Μανχάταν» = Miracle on 34th Street).
 List<String[]> justWatchXmas(List<String[]> provs)throws Exception{
  String query="query GetPopularTitles($country: Country!, $language: Language!, $first: Int!, $filter: TitleFilter, $sortBy: PopularTitlesSorting!) { popularTitles(country: $country, first: $first, filter: $filter, sortBy: $sortBy) { edges { node { objectType content(country: $country, language: $language) { title originalTitle originalReleaseYear posterUrl shortDescription scoring { imdbScore } } offers(country: $country, platform: WEB) { monetizationType standardWebURL package { shortName clearName } } } } } }";
  List<String[]> out=new ArrayList<>();Set<String> seen=new HashSet<>();
  for(String[] pr:provs){
   if(pr[2].isEmpty()||pr[0].equals("YouTube"))continue;
   StringBuilder pk=new StringBuilder();
   for(String sh:pr[2].split(",")){if(sh.equals("ytr"))continue;
    if(pk.length()>0)pk.append(",");pk.append(JSONObject.quote(sh));}
   if(pk.length()==0)continue;
   for(String sq:themeQueries()){
    String body="{\"operationName\":\"GetPopularTitles\",\"variables\":{\"country\":\"GR\",\"language\":\"el\",\"first\":30,"
     +"\"filter\":{\"packages\":["+pk+"],\"monetizationTypes\":[\"FLATRATE\",\"FREE\",\"ADS\"],\"searchQuery\":"+JSONObject.quote(sq)+"},"
     +"\"sortBy\":\"POPULAR\"},\"query\":"+JSONObject.quote(query)+"}";
    String resp=httpPostJson("https://apis.justwatch.com/graphql",body);
    try{Thread.sleep(250);}catch(Exception e){}
    if(resp==null||resp.isEmpty())continue;
    JSONObject root=new JSONObject(resp);
    if(root.has("errors"))continue;
    JSONArray edges=root.getJSONObject("data").getJSONObject("popularTitles").getJSONArray("edges");
    for(int i=0;i<edges.length();i++){
     JSONObject node=edges.getJSONObject(i).getJSONObject("node");
     JSONObject content=node.optJSONObject("content");if(content==null)continue;
     String title=content.optString("title","");
     if(title.isEmpty()||!isThemeTitle(title,content.optString("originalTitle","")))continue;
     JSONArray offers=node.optJSONArray("offers");if(offers==null)continue;
     String poster=content.optString("posterUrl","");
     if(poster.startsWith("/"))poster="https://images.justwatch.com"+poster;
     poster=poster.replace("{profile}","s166").replace("{format}","jpg").replace("/s718/","/s166/");
     JSONObject scoring=content.optJSONObject("scoring");
     double imdb=scoring==null?0:scoring.optDouble("imdbScore",0);
     for(int j=0;j<offers.length();j++){
      JSONObject o=offers.getJSONObject(j);
      JSONObject pack=o.optJSONObject("package");if(pack==null)continue;
      String sh=pack.optString("shortName","");
      boolean mine=false;
      for(String x:pr[2].split(","))if(x.equals(sh))mine=true;
      if(!mine)continue;
      String key=normText(title)+"|"+pr[0];
      if(seen.contains(key))continue;seen.add(key);
      int yr=content.optInt("originalReleaseYear",0);
      out.add(new String[]{title,yr==0?"":String.valueOf(yr),
       pr[0],pr[1],o.optString("standardWebURL",""),poster,
       "SHOW".equals(node.optString("objectType",""))?"Σειρά":"Ταινία",
       content.optString("shortDescription",""),imdb>0?String.format(Locale.US,"%.1f",imdb):""});
      break;
     }
    }
   }
  }
  return out;
 }

 // EPG: Greek movie titles from public EPG (ext.greektv.app)
 // for Magenta/Nova/ERTFLIX in the seasonal filter, with
 // date/time/channel + plot (user idea 19/12). No EPG posters,
 // so the channel-zone photo is used.
 List<String[]> epgThemeTitles(List<String[]> provs){
  List<String[]> out=new ArrayList<>();
  try{
   Map<String,String[]> chMap=new HashMap<>();
   String magP="https://media.ladylike.gr/ldl-images/Untitled-Design-1-10.jpg";
   String novaP="https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi5maCYYPzSm4oII1SQfNcN9pRiYps5zZXbN6AgumHXnTv2i-JBHOSpS99TDZuSz5ZpfqyJmM681BcEUmqLqiIrm8NNhVAdTM2OosflSmIs2rcZ6zvv0FPnC7fB33r6Q76RvrOrCEfMQdCk2YBDk2QADT9a_kIcdqnKQVvHiq1jeLlTT63H_9tEss3U_w9Q/s1600/OKLDJ261273B455JB05FYTBB2.jpg";
   String ertP="https://znews.gr/wp-content/uploads/2026/12/xristougenna-ertflix.jpg";
   for(int i=1;i<=3;i++)chMap.put("magenta_cinema_"+i,new String[]{"Magenta TV","Magenta Cinema "+i,magP,"https://www.cosmote.gr"});
   for(int i=1;i<=4;i++)chMap.put("novacinema"+i,new String[]{"EON","Novacinema"+i,novaP,"https://nova.gr"});
   for(int i=1;i<=3;i++)chMap.put("ert"+i,new String[]{"ERTFLIX","ΕΡΤ"+i,ertP,"https://www.ertflix.gr"});
   java.text.SimpleDateFormat nowF=new java.text.SimpleDateFormat("yyyyMMddHHmmss",Locale.ROOT);
   long now=System.currentTimeMillis();
   String from=nowF.format(new java.util.Date(now-2L*3600*1000));
   String to=nowF.format(new java.util.Date(now+7L*24*3600*1000));
   HttpURLConnection c=(HttpURLConnection)new URL("https://ext.greektv.app/epg/epg.xml").openConnection();
   c.setConnectTimeout(10000);c.setReadTimeout(30000);
   c.setRequestProperty("User-Agent","Mozilla/5.0 (Linux; Android)");
   BufferedReader br=new BufferedReader(new InputStreamReader(c.getInputStream(),"UTF-8"));
   String line,start="",chan="",title="",desc="";boolean inP=false;
   Set<String> seen=new HashSet<>();Map<String,Integer> perProv=new HashMap<>();
   String[] days={"Κυρ","Δευ","Τρι","Τετ","Πεμ","Παρ","Σάβ"};
   while((line=br.readLine())!=null){
    String t=line.trim();
    if(t.startsWith("<programme ")){
     inP=true;title="";desc="";
     java.util.regex.Matcher mm=java.util.regex.Pattern.compile("start=\"(\\d{14})[^\"]*\"[^>]*channel=\"([^\"]+)\"").matcher(t);
     if(mm.find()){start=mm.group(1);chan=mm.group(2);}else{start="";chan="";}
    }else if(inP&&t.startsWith("<title")){
     title=t.replaceAll("<[^>]+>","").replaceAll("^\\[K[^\\]]*\\]\\s*","");
   }else if(inP&&t.startsWith("<desc")){
     desc=t.replaceAll("<[^>]+>","");
    }else if(inP&&t.startsWith("</programme>")){
     inP=false;
     String[] cm=chMap.get(chan);
     if(cm==null||title.isEmpty()||start.compareTo(from)<0||start.compareTo(to)>0)continue;
     String prov=cm[0];
     String pkg=null;for(String[] pr:provs)if(pr[0].equals(prov))pkg=pr[1]; if(pkg==null)continue;
     int hour=Integer.parseInt(start.substring(8,10));
     boolean zone=xmasSeason()&&chan.equals("novacinema2")&&hour>=18;
     if(title.contains("Κινηματογραφικά Νέα"))continue;
     if(!zone&&!epgThemeMatch(title))continue;
     String key=prov+"|"+normText(title);
     if(seen.contains(key))continue;
     int cnt=perProv.containsKey(prov)?perProv.get(prov):0;
     if(cnt>=30)continue;
     seen.add(key);perProv.put(prov,cnt+1);
     java.util.Calendar cal=java.util.Calendar.getInstance();
     cal.set(Integer.parseInt(start.substring(0,4)),Integer.parseInt(start.substring(4,6))-1,
      Integer.parseInt(start.substring(6,8)));
     String when=days[cal.get(java.util.Calendar.DAY_OF_WEEK)-1]+" "
      +start.substring(6,8)+"/"+start.substring(4,6)+" "
      +start.substring(8,10)+":"+start.substring(10,12);
     String plot=(desc==null?"":desc.trim());
     plot=(plot.isEmpty()?"":plot+"\n")+"📺 "+cm[1]+" · "+when+" (από το πρόγραμμα EPG)";
     out.add(new String[]{title,when+" · "+cm[1],prov,pkg,cm[3],cm[2],
      "Ταινία",plot,""});
    }
   }
   br.close();
  }catch(Exception e){}
  return out;
 }
 boolean epgThemeMatch(String title){
  if(isThemeTitle(title,""))return true;
  if(!xmasSeason())return false;
  String n=normText(title);
  for(String k:new String[]{"βηθλεεμ","καρυοθραυστ","nutcracker","χιον","snow",
   "winter","χειμων","ταρανδ","reindeer","καλαντα","ξωτικ","merry","jingle",
   "christmas","χριστουγενν","santa","βασιλη","grinch","noelle","νοελ"})
   if(n.contains(normText(k)))return true;
  return false;
 }
 List<String[]> justWatchTitles(List<String> shorts,Map<String,String[]> byShort)throws Exception{
  // v7.5: separate MOVIE and SHOW queries (combined trending was
  // almost all series: 23/24 shows live-checked 16/12), 30 each,
  // and one row per installed provider offering the title, so the
  // provider-icon filter never hides a title that is also on the
  // selected app. Cache (3h) keeps this to 2 queries per refresh.
  StringBuilder pk=new StringBuilder();
  for(String sh:shorts){if(pk.length()>0)pk.append(",");pk.append(JSONObject.quote(sh));}
  String query="query GetPopularTitles($country: Country!, $language: Language!, $first: Int!, $filter: TitleFilter, $sortBy: PopularTitlesSorting!) { popularTitles(country: $country, first: $first, filter: $filter, sortBy: $sortBy) { edges { node { objectType content(country: $country, language: $language) { title originalReleaseYear posterUrl shortDescription scoring { imdbScore } } offers(country: $country, platform: WEB) { monetizationType standardWebURL package { shortName clearName } } } } } }";
  List<String[]> out=new ArrayList<>();Set<String> seen=new HashSet<>();
  String[] types={"MOVIE","SHOW"};
  for(String type:types){
   boolean got=false;
   String[] sorts={"TRENDING","POPULAR"};
   for(String sort:sorts){
    if(got)break;
    String body="{\"operationName\":\"GetPopularTitles\",\"variables\":{\"country\":\"GR\",\"language\":\"el\",\"first\":30,"
     +"\"filter\":{\"packages\":["+pk+"],\"monetizationTypes\":[\"FLATRATE\",\"FREE\",\"ADS\"],\"objectTypes\":[\""+type+"\"]},"
     +"\"sortBy\":\""+sort+"\"},\"query\":"+JSONObject.quote(query)+"}";
    String resp=httpPostJson("https://apis.justwatch.com/graphql",body);
    if(resp==null||resp.isEmpty())continue;
    JSONObject root=new JSONObject(resp);
    if(root.has("errors"))continue;
    JSONArray edges=root.getJSONObject("data").getJSONObject("popularTitles").getJSONArray("edges");
    for(int i=0;i<edges.length();i++){
     JSONObject node=edges.getJSONObject(i).getJSONObject("node");
     JSONObject content=node.optJSONObject("content");if(content==null)continue;
     String title=content.optString("title","");if(title.isEmpty())continue;
     JSONArray offers=node.optJSONArray("offers");if(offers==null)continue;
     String poster=content.optString("posterUrl","");
     if(poster.startsWith("/"))poster="https://images.justwatch.com"+poster;
     poster=poster.replace("{profile}","s166").replace("{format}","jpg").replace("/s718/","/s166/");
     JSONObject scoring=content.optJSONObject("scoring");
     double imdb=scoring==null?0:scoring.optDouble("imdbScore",0);
     Set<String> provDone=new HashSet<>();
     for(int j=0;j<offers.length();j++){
      JSONObject o=offers.getJSONObject(j);
      JSONObject pack=o.optJSONObject("package");if(pack==null)continue;
      String sh=pack.optString("shortName","");
      if(!byShort.containsKey(sh)||provDone.contains(sh))continue;
      provDone.add(sh);
      String[] chosen=byShort.get(sh);
      String key=normText(title)+"|"+chosen[0];
      if(seen.contains(key))continue;seen.add(key);got=true;
      int yr=content.optInt("originalReleaseYear",0);
      out.add(new String[]{title,yr==0?"":String.valueOf(yr),
       chosen[0],chosen[1],o.optString("standardWebURL",""),poster,
       "SHOW".equals(node.optString("objectType",""))?"Σειρά":"Ταινία",
       content.optString("shortDescription",""),imdb>0?String.format(Locale.US,"%.1f",imdb):""});
     }
    }
   }
  }
  return out;
 }
 String httpPostJson(String url,String body){
  try{
   HttpURLConnection c=(HttpURLConnection)new URL(url).openConnection();
   c.setConnectTimeout(9000);c.setReadTimeout(9000);c.setRequestMethod("POST");c.setDoOutput(true);
   c.setRequestProperty("Content-Type","application/json");
   c.setRequestProperty("User-Agent","Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36");
   c.setRequestProperty("Accept-Language","el-GR,el;q=0.9");
   c.setRequestProperty("Origin","https://www.justwatch.com");
   c.setRequestProperty("Referer","https://www.justwatch.com/gr");
   OutputStream os=c.getOutputStream();os.write(body.getBytes("UTF-8"));os.close();
   InputStream in=c.getResponseCode()>=400?c.getErrorStream():c.getInputStream();
   if(in==null)return "";
   BufferedReader br=new BufferedReader(new InputStreamReader(in,"UTF-8"));
   StringBuilder sb=new StringBuilder();String l;
   while((l=br.readLine())!=null&&sb.length()<2000000)sb.append(l);
   return sb.toString();
  }catch(Exception e){return "";}
 }
 // v7.22: group per-provider rows into ONE title (poster once,
 // every provider kept for logos/open targets). APP cards stay
 // one per Greek service.
 List<List<String[]>> libGroups(List<String[]> items){
  Map<String,List<String[]>> map=new LinkedHashMap<>();
  for(String[] it:items){
   if(it.length<7)continue;
   String key=it[6].equals("APP")?"APP|"+it[2]+"|"+it[0]
    :normText(it[0])+"|"+it[6]+"|"+it[1];
   List<String[]> g=map.get(key);
   if(g==null){g=new ArrayList<>();map.put(key,g);}
   boolean dup=false;
   for(String[] m:g)if(m[2].equals(it[2]))dup=true;
   if(!dup)g.add(it);
  }
  return new ArrayList<>(map.values());
 }
 LinearLayout libLogoStrip(List<String[]> group,int sizeDp){
  LinearLayout strip=row();
  Set<String> seenPkg=new HashSet<>();
  for(String[] m:group){
   if(m.length<4||m[3]==null||m[3].isEmpty()||!seenPkg.add(m[3]))continue;
   ImageView iv=new ImageView(this);iv.setScaleType(ImageView.ScaleType.FIT_CENTER);
   iv.setContentDescription(m[2]);
   try{iv.setImageDrawable(getPackageManager().getApplicationIcon(m[3]));}
   catch(Exception e){continue;}
   LinearLayout.LayoutParams lp=new LinearLayout.LayoutParams(dp(sizeDp),dp(sizeDp));
   lp.setMargins(0,dp(4),dp(8),0);strip.addView(iv,lp);
  }
  return strip;
 }
 void showLibraryInfo(List<String[]> group){
  if(group==null||group.isEmpty())return;
  String[] it=group.get(0);
  Dialog d=glassDialog();
  LinearLayout root=panelRootCompact();
  LinearLayout body=row();body.setGravity(Gravity.TOP);
  ImageView poster=new ImageView(this);poster.setScaleType(ImageView.ScaleType.CENTER_CROP);
  GradientDrawable pg=new GradientDrawable();pg.setColor(Color.argb(170,18,26,40));
  pg.setCornerRadius(dp(14));poster.setBackground(pg);poster.setClipToOutline(true);
  body.addView(poster,new LinearLayout.LayoutParams(dp(150),dp(214)));
  if(!it[5].isEmpty())loadPoster(poster,it[5].replace("/s166/","/s718/"));
  else{try{poster.setImageDrawable(getPackageManager().getApplicationIcon(it[3]));
   poster.setScaleType(ImageView.ScaleType.FIT_CENTER);}catch(Exception e){}}
  LinearLayout txt=new LinearLayout(this);txt.setOrientation(LinearLayout.VERTICAL);
  LinearLayout.LayoutParams txp=new LinearLayout.LayoutParams(0,-2,1);
  txp.setMargins(dp(24),0,0,0);
  txt.addView(tv(it[0],30,true,panelFg()));
  String sub=(it[6].equals("APP")?"":it[6])+(it[1].isEmpty()?"":" · "+it[1])
   +(it.length>8&&!it[8].isEmpty()?" · ★ IMDb "+it[8]:"");
  if(!sub.isEmpty())txt.addView(tv(sub,17,true,panelMuted()));
  String desc="";
  for(String[] m:group)if(m.length>7&&m[7].length()>desc.length())desc=m[7];
  if(desc.isEmpty())desc="Δεν υπάρχει περιγραφή για αυτόν τον τίτλο.";
  ScrollView dsv=new ScrollView(this);
  TextView dt=tv(desc,18,false,panelFg());dt.setLineSpacing(4f,1.25f);
  dsv.addView(dt);
  LinearLayout.LayoutParams dsp=new LinearLayout.LayoutParams(-1,0,1);
  dsp.setMargins(0,dp(12),0,dp(8));txt.addView(dsv,dsp);
  txt.addView(tv("Πατήστε logo για να ανοίξει:",15,true,panelMuted()));
  LinearLayout logos=row();
  final int[] cur={0};final List<View> cells=new ArrayList<>();
  final Runnable[] paintLogos=new Runnable[1];
  paintLogos[0]=()->{
   for(int i=0;i<cells.size();i++){
    View c=cells.get(i);boolean on=i==cur[0];
    GradientDrawable g=grad(new int[]{on?alpha(darken(accent(),16),230)
     :Color.argb(90,30,50,88),on?alpha(darken(accent(),70),220)
     :Color.argb(80,18,34,64)},18);
    g.setStroke(on?3:1,on?Color.WHITE:Color.argb(120,255,255,255));
    c.setBackground(g);c.setScaleX(on?1.07f:1f);c.setScaleY(on?1.07f:1f);
   }};
  for(final String[] m:group){
   LinearLayout cell=new LinearLayout(this);cell.setOrientation(LinearLayout.VERTICAL);
   cell.setGravity(Gravity.CENTER);cell.setContentDescription(m[2]);
   cell.setPadding(dp(8),dp(6),dp(8),dp(6));
   ImageView iv=new ImageView(this);iv.setScaleType(ImageView.ScaleType.FIT_CENTER);
   try{iv.setImageDrawable(getPackageManager().getApplicationIcon(m[3]));}
   catch(Exception e){}
   cell.addView(iv,new LinearLayout.LayoutParams(dp(44),dp(44)));
   TextView nm=tv(m[2],13,true,panelFg());nm.setGravity(Gravity.CENTER);
   cell.addView(nm);
   final int idx=cells.size();
   cell.setOnClickListener(v->{cur[0]=idx;paintLogos[0].run();
    d.dismiss();openLibraryItem(m);});
   LinearLayout.LayoutParams cp=new LinearLayout.LayoutParams(-2,-2);
   cp.setMargins(0,dp(8),dp(12),0);logos.addView(cell,cp);cells.add(cell);
  }
  txt.addView(logos);
  body.addView(txt,txp);
  root.addView(body,new LinearLayout.LayoutParams(-1,0,1));
  root.addView(panelFooter(d,null));
  showPanelFull(d,root);
  paintLogos[0].run();
  final boolean[] okDown={false};
  d.setOnKeyListener((dialog,code,ev)->{
   if(ev.getAction()==KeyEvent.ACTION_DOWN){
    if(code==KeyEvent.KEYCODE_DPAD_LEFT&&cur[0]>0){cur[0]--;paintLogos[0].run();return true;}
    if(code==KeyEvent.KEYCODE_DPAD_RIGHT&&cur[0]<group.size()-1){cur[0]++;paintLogos[0].run();return true;}
    if(code==KeyEvent.KEYCODE_BACK){d.dismiss();return true;}
    if(code==KeyEvent.KEYCODE_DPAD_CENTER||code==KeyEvent.KEYCODE_ENTER){
     if(ev.getRepeatCount()==0)okDown[0]=true;return true;}
   }
   if(ev.getAction()==KeyEvent.ACTION_UP
      &&(code==KeyEvent.KEYCODE_DPAD_CENTER||code==KeyEvent.KEYCODE_ENTER)&&okDown[0]){
    okDown[0]=false;d.dismiss();openLibraryItem(group.get(cur[0]));return true;}
   return false;
  });
 }
 void showLibraryPanel(){
  if(libXmas.isEmpty())libXmas=loadXmasCache();
  if(!libHasTitles(libItems)||!libHasTitles(libXmas))loadLibrary(true);
  Dialog d=glassDialog();
  LinearLayout root=panelRootCompact(); // v7.6 no big headers
  // providers: installed list if known, else distinct from items
  List<String[]> provs=new ArrayList<>();
  if(libProviders!=null&&!libProviders.isEmpty())provs.addAll(libProviders);
  else{Set<String> seenP=new HashSet<>();
   for(String[] it:libItems)if(seenP.add(it[2]))provs.add(new String[]{it[2],it[3],""});}
  final String[] typeNames=new String[]{"Όλα","Ταινίες","Σειρές",themeLabel()};
  final int[] selType={Math.max(0,Math.min(typeNames.length-1,sp.getInt("libType75",0)))};
  final String[] selProv={sp.getString("libProv75","")};
  boolean provOk=selProv[0].isEmpty();
  for(String[] pr:provs)if(pr[0].equals(selProv[0]))provOk=true;
  if(!provOk)selProv[0]="";
  final int[] zone={2},typeCur={selType[0]},provCur={0},rowCur={0};
  for(int i=0;i<provs.size();i++)if(provs.get(i)[0].equals(selProv[0]))provCur[0]=i+1;
  LinearLayout typeRow=row();typeRow.setPadding(dp(4),dp(2),dp(4),dp(0));
  root.addView(typeRow);
  HorizontalScrollView provScroll=new HorizontalScrollView(this);
  provScroll.setHorizontalScrollBarEnabled(false);
  LinearLayout provRow=row();provRow.setPadding(dp(4),dp(2),dp(4),dp(2));
  provScroll.addView(provRow);root.addView(provScroll);
  TextView info=tv("",13,true,panelMuted());info.setPadding(dp(8),dp(0),dp(8),dp(2));
  root.addView(info);
  ScrollView sv=new ScrollView(this);sv.setFillViewport(true);
  LinearLayout list=new LinearLayout(this);list.setOrientation(LinearLayout.VERTICAL);
  list.setPadding(2,6,2,10);sv.addView(list);
  root.addView(sv,new LinearLayout.LayoutParams(-1,0,1));
  LinearLayout foot=panelFooter(d,null);root.addView(foot);
  Button closeBtn=null;
  for(int i=0;i<foot.getChildCount();i++)if(foot.getChildAt(i) instanceof Button)closeBtn=(Button)foot.getChildAt(i);
  if(closeBtn!=null)closeBtn.setFocusable(false);
  final Button fClose=closeBtn;
  final List<View> rowViews=new ArrayList<>();final List<String[]> rows=new ArrayList<>();final List<List<String[]>> rowGroups=new ArrayList<>();
  // v7.33: in 🎄 mode only providers that actually have festive
  // titles/cards are shown (YouTube never, user request) - no
  // more «0 τίτλοι» empty screens
  final List<String[]> visProvs=new ArrayList<>(provs);
  final Runnable refreshVis=()->{
   visProvs.clear();
   if(selType[0]==3){
    Set<String> has=new HashSet<>();
    for(String[] it:libXmas)has.add(it[2]);
    for(String[] pr:provs){
     if(pr[0].equals("YouTube"))continue;
     if(libXmas.isEmpty()||has.contains(pr[0]))visProvs.add(pr);
    }
    if(!selProv[0].isEmpty()&&!libXmas.isEmpty()&&!has.contains(selProv[0])){
     selProv[0]="";sp.edit().putString("libProv75","").apply();
    }
   }else visProvs.addAll(provs);
   provCur[0]=0;
   for(int i=0;i<visProvs.size();i++)if(visProvs.get(i)[0].equals(selProv[0]))provCur[0]=i+1;
  };
  final Runnable[] rebuild=new Runnable[1];final Runnable[] paint=new Runnable[1];
  paint[0]=()->{
   // type chips
   typeRow.removeAllViews();
   for(int i=0;i<typeNames.length;i++){
    Button c=filterChip((i==0?"🎬 ":"")+typeNames[i],selType[0]==i,zone[0]==0&&typeCur[0]==i);
    c.setTextSize(15);
    LinearLayout.LayoutParams cp=new LinearLayout.LayoutParams(-2,dp(36));
    cp.setMargins(0,0,dp(10),0);typeRow.addView(c,cp);
   }
   // provider icons (small, real app icons - no text labels)
   provRow.removeAllViews();
   for(int i=0;i<=visProvs.size();i++){
    boolean all=i==0;String pname=all?"":visProvs.get(i-1)[0];
    boolean selected=all?selProv[0].isEmpty():selProv[0].equals(pname);
    boolean cursor=zone[0]==1&&provCur[0]==i;
    LinearLayout box=new LinearLayout(this);box.setOrientation(LinearLayout.VERTICAL);
    box.setGravity(Gravity.CENTER);box.setContentDescription(all?"Όλες οι εφαρμογές":pname);
    GradientDrawable g=selected
     ?grad(new int[]{alpha(darken(accent(),8),235),alpha(darken(accent(),64),225)},20)
     :grad(new int[]{Color.argb(105,40,64,110),Color.argb(90,22,40,78)},20);
    g.setStroke(cursor?4:(selected?2:1),cursor?Color.WHITE:Color.argb(150,255,255,255));
    box.setBackground(g);box.setScaleX(cursor?1.08f:1f);box.setScaleY(cursor?1.08f:1f);
    if(all){TextView t=tv("🎬",17,false,panelFg());t.setGravity(Gravity.CENTER);box.addView(t);}
    else{
     ImageView iv=new ImageView(this);iv.setScaleType(ImageView.ScaleType.FIT_CENTER);
     try{iv.setImageDrawable(getPackageManager().getApplicationIcon(visProvs.get(i-1)[1]));}
     catch(Exception e){iv.setImageDrawable(null);}
     box.addView(iv,new LinearLayout.LayoutParams(dp(29),dp(29)));
    }
    LinearLayout.LayoutParams bp=new LinearLayout.LayoutParams(dp(46),dp(42));
    bp.setMargins(0,0,dp(10),0);provRow.addView(box,bp);
    if(cursor){final View fb=box;provScroll.post(()->provScroll.smoothScrollTo(Math.max(0,fb.getLeft()-dp(30)),0));}
   }
   for(int i=0;i<rowViews.size();i++){
    View r=rowViews.get(i);boolean on=zone[0]==2&&i==rowCur[0];
    GradientDrawable g=on?(dark?grad(new int[]{alpha(darken(accent(),16),230),alpha(darken(accent(),74),220)},24)
     :grad(new int[]{Color.argb(250,255,255,255),Color.argb(240,214,234,255)},24))
     :grad(new int[]{Color.argb(0,0,0,0),Color.argb(0,0,0,0)},24);
    g.setStroke(on?3:0,Color.WHITE);r.setBackground(g);
    r.setScaleX(on?1.015f:1f);r.setScaleY(on?1.015f:1f);
    if(on){final View fr=r;sv.post(()->sv.smoothScrollTo(0,Math.max(0,fr.getTop()-dp(10))));}
   }
   if(fClose!=null){
    boolean on=zone[0]==3;
    GradientDrawable g=dark?grad(new int[]{on?alpha(darken(accent(),16),230):Color.argb(120,52,84,140),
     on?Color.argb(220,38,88,170):Color.argb(105,24,48,92)},24)
     :grad(new int[]{Color.argb(235,255,255,255),Color.argb(220,224,238,255)},24);
    g.setStroke(on?3:1,on?Color.WHITE:Color.argb(95,255,255,255));fClose.setBackground(g);
   }
  };
  rebuild[0]=()->{
   refreshVis.run();
   rows.clear();rowGroups.clear();rowViews.clear();list.removeAllViews();
   for(List<String[]> group:libGroups(selType[0]==3?libXmas:libItems)){
    String[] it=group.get(0);
    if(selType[0]==3&&it[2].equals("YouTube"))continue;
    if(selType[0]==1&&!it[6].equals("Ταινία"))continue;
    if(selType[0]==2&&!it[6].equals("Σειρά"))continue;
    if(!selProv[0].isEmpty()){
     boolean has=false;
     for(String[] m:group)if(m[2].equals(selProv[0]))has=true;
     if(!has)continue;
    }
    rows.add(it);rowGroups.add(group);
   }
   if(rowCur[0]>=rows.size())rowCur[0]=Math.max(0,rows.size()-1);
   info.setText((selProv[0].isEmpty()?"Όλες οι εφαρμογές":selProv[0])+" · "+typeNames[selType[0]]
    +" · "+rows.size()+" τίτλοι");
   if(rows.isEmpty()){
    TextView t=tv(selType[0]==3
      ?themeIcon()+" Φορτώνουν οι τίτλοι θέματος… Κλείστε και ξανανοίξτε σε λίγα δευτερόλεπτα."
      :libItems.isEmpty()
      ?(libProvCount==0?"Δεν βρέθηκε εγκατεστημένη εφαρμογή ταινιών/σειρών (Netflix, Disney+, ERTFLIX, Magenta TV κ.λπ.)."
                       :"Φόρτωση τίτλων… Κλείστε και ξανανοίξτε σε λίγα δευτερόλεπτα.")
      :"Κανένας τίτλος με αυτά τα φίλτρα. Δοκιμάστε «Όλα» ή άλλη εφαρμογή.",19,false,panelFg());
    t.setPadding(8,16,8,16);list.addView(t);
   }
   for(int ri=0;ri<rows.size();ri++){
    final String[] it=rows.get(ri);final List<String[]> group=rowGroups.get(ri);
    LinearLayout card=row();card.setGravity(Gravity.TOP);card.setPadding(dp(10),dp(6),dp(10),dp(6));
    ImageView poster=new ImageView(this);poster.setScaleType(ImageView.ScaleType.CENTER_CROP);
    GradientDrawable pg=new GradientDrawable();pg.setColor(Color.argb(170,18,26,40));pg.setCornerRadius(dp(10));
    poster.setBackground(pg);poster.setClipToOutline(true);
    card.addView(poster,new LinearLayout.LayoutParams(dp(52),dp(74)));
    LinearLayout txt=new LinearLayout(this);txt.setOrientation(LinearLayout.VERTICAL);
    LinearLayout.LayoutParams txp=new LinearLayout.LayoutParams(0,-2,1);txp.setMargins(dp(16),0,0,0);
    TextView tt=tv(it[0],20,true,panelFg());tt.setMaxLines(2);tt.setEllipsize(TextUtils.TruncateAt.END);
    txt.addView(tt);
    String sub=(it[6].equals("APP")?"":it[6])+(it[1].isEmpty()?"":" · "+it[1])
      +(it.length>8&&!it[8].isEmpty()?" · ★ IMDb "+it[8]:"");
    TextView st=tv(sub,14,true,dark?Color.argb(225,190,220,250):panelMuted());
    LinearLayout.LayoutParams stp=new LinearLayout.LayoutParams(-1,-2);stp.setMargins(0,dp(3),0,dp(5));
    txt.addView(st,stp);
    if(it.length>7&&!it[7].isEmpty()){
     TextView desc=tv(it[7],13,false,panelMuted());
     desc.setMaxLines(2);desc.setEllipsize(TextUtils.TruncateAt.END);desc.setLineSpacing(3f,1.16f);
     txt.addView(desc);
    }
    txt.addView(libLogoStrip(group,26));
    card.addView(txt,txp);
    LinearLayout.LayoutParams cp=new LinearLayout.LayoutParams(-1,-2);cp.setMargins(0,dp(3),0,dp(3));
    card.setOnClickListener(v->showLibraryInfo(group));
    list.addView(card,cp);rowViews.add(card);
    if(!it[5].isEmpty())loadPoster(poster,it[5]);
    else{try{poster.setImageDrawable(getPackageManager().getApplicationIcon(it[3]));
     poster.setScaleType(ImageView.ScaleType.FIT_CENTER);}catch(Exception e){}}
   }
   paint[0].run();
  };
  libPanelRebuild=()->{if(libProviders!=null&&!libProviders.isEmpty()){provs.clear();provs.addAll(libProviders);} rebuild[0].run();paint[0].run();}; d.setOnDismissListener(dg->libPanelRebuild=null);
  rebuild[0].run();
  showPanelBig(d,root);
  final boolean[] okDown={false};
  d.setOnKeyListener((dialog,code,ev)->{
   if(ev.getAction()==KeyEvent.ACTION_DOWN){
    if(code==KeyEvent.KEYCODE_DPAD_LEFT||code==KeyEvent.KEYCODE_DPAD_RIGHT){
     int dir=code==KeyEvent.KEYCODE_DPAD_RIGHT?1:-1;
     if(zone[0]==0)typeCur[0]=Math.max(0,Math.min(typeNames.length-1,typeCur[0]+dir));
     else if(zone[0]==1)provCur[0]=Math.max(0,Math.min(visProvs.size(),provCur[0]+dir));
     paint[0].run();return true;
    }
    if(code==KeyEvent.KEYCODE_DPAD_DOWN){
     if(zone[0]<2)zone[0]++;
     else if(zone[0]==2){if(rowCur[0]<rows.size()-1)rowCur[0]++;else zone[0]=3;}
     paint[0].run();return true;
    }
    if(code==KeyEvent.KEYCODE_DPAD_UP){
     if(zone[0]==3)zone[0]=rows.isEmpty()?1:2;
     else if(zone[0]==2){if(rowCur[0]>0)rowCur[0]--;else zone[0]=1;}
     else if(zone[0]==1)zone[0]=0;
     paint[0].run();return true;
    }
    if(code==KeyEvent.KEYCODE_BACK){d.dismiss();return true;}
    if(code==KeyEvent.KEYCODE_DPAD_CENTER||code==KeyEvent.KEYCODE_ENTER){
     if(ev.getRepeatCount()==0)okDown[0]=true;return true;
    }
   }
   if(ev.getAction()==KeyEvent.ACTION_UP
      &&(code==KeyEvent.KEYCODE_DPAD_CENTER||code==KeyEvent.KEYCODE_ENTER)&&okDown[0]){
    okDown[0]=false;
    if(zone[0]==0){selType[0]=typeCur[0];sp.edit().putInt("libType75",selType[0]).apply();rowCur[0]=0;rebuild[0].run();}
    else if(zone[0]==1){selProv[0]=provCur[0]==0||provCur[0]>visProvs.size()?"":visProvs.get(provCur[0]-1)[0];
     sp.edit().putString("libProv75",selProv[0]).apply();rowCur[0]=0;rebuild[0].run();}
    else if(zone[0]==2&&!rows.isEmpty()){showLibraryInfo(rowGroups.get(rowCur[0]));}
    else if(zone[0]==3)d.dismiss();
    return true;
   }
   return false;
  });
 }
 void loadPoster(final ImageView iv,final String url){
  new Thread(()->{try{
   HttpURLConnection c=(HttpURLConnection)new URL(url).openConnection();
   c.setConnectTimeout(8000);c.setReadTimeout(8000);
   c.setRequestProperty("User-Agent","Mozilla/5.0");
   final Bitmap bmp=BitmapFactory.decodeStream(c.getInputStream());
   if(bmp!=null)runOnUiThread(()->iv.setImageBitmap(bmp));
  }catch(Exception e){}}).start();
 }
 void openLibraryItem(String[] it){
  stopRadio();if(mmPlaying)mmStop();
  // v7.3 Netflix: on the device both https://.../title/<id> and
  // nflx://.../title/<id> (source as an extra) landed on the
  // Netflix HOME menu (user test 16/12). The form that opens a
  // specific title on Android TV is the https title URL with
  // ?source=30 IN the URL, sent explicitly to the TV app's
  // MainActivity with the LEANBACK_LAUNCHER category.
  if(it[2].equals("Netflix")&&it[4]!=null&&!it[4].isEmpty()){
   String id="";
   java.util.regex.Matcher m=java.util.regex.Pattern.compile("/(?:title|watch)/(\\d+)").matcher(it[4]);
   if(m.find())id=m.group(1);
   if(!id.isEmpty()){
    String[] urls={"https://www.netflix.com/title/"+id+"?source=30",
                   "http://www.netflix.com/watch/"+id+"?source=30",
                   "nflx://www.netflix.com/title/"+id+"?source=30"};
    for(String u:urls){
     try{
      Intent i=new Intent(Intent.ACTION_VIEW,Uri.parse(u));
      i.setClassName(it[3],it[3]+".MainActivity");
      i.addCategory(Intent.CATEGORY_LEANBACK_LAUNCHER);
      i.putExtra("source","30");
      i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK|Intent.FLAG_ACTIVITY_CLEAR_TOP);
      startActivity(i);return;
     }catch(Exception e){}
     try{
      Intent i=new Intent(Intent.ACTION_VIEW,Uri.parse(u));
      i.setPackage(it[3]);i.addCategory(Intent.CATEGORY_DEFAULT);
      i.putExtra("source","30");
      i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
      startActivity(i);return;
     }catch(Exception e){}
    }
   }
  }
  // v7.38: Greek EPG/zone items (Magenta TV/EON/ERTFLIX) carry
  // only a website URL, not a title deep link - firing
  // ACTION_VIEW at it on a box with no browser gave the system
  // toast «Δεν υπάρχει εφαρμογή...» (user screenshot 19/12).
  // Launch the app package directly instead.
  boolean greekProv=it[2].equals("Magenta TV")||it[2].equals("EON")
   ||it[2].equals("Nova")||it[2].equals("ERTFLIX")
   ||it[6].equals("APP");
  // deep link straight to the title inside its own app
  if(!greekProv&&it[4]!=null&&!it[4].isEmpty()){
   try{
    Intent i=new Intent(Intent.ACTION_VIEW,Uri.parse(it[4]));
    i.setPackage(it[3]);i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
    if(getPackageManager().resolveActivity(i,0)!=null){startActivity(i);return;}
   }catch(Exception e){}
   try{
    Intent i=new Intent(Intent.ACTION_VIEW,Uri.parse(it[4]));
    i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
    // resolve-check first: never fire an intent nothing handles
    if(getPackageManager().resolveActivity(i,0)!=null){startActivity(i);return;}
   }catch(Exception e){}
  }
  try{
   Intent i=getPackageManager().getLeanbackLaunchIntentForPackage(it[3]);
   if(i==null)i=getPackageManager().getLaunchIntentForPackage(it[3]);
   if(i!=null){i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);startActivity(i);return;}
  }catch(Exception e){}
  Toast.makeText(this,"Δεν άνοιξε το "+it[2],Toast.LENGTH_SHORT).show();
 }
 // ---- radio ----
 // v7.5 radio categories from radio-browser tags + name keywords.
 // Tags are community data and imperfect, so keyword rules for the
 // well-known Greek talk/sport stations come first; the rest fall
 // back to Μουσική. Field [5]="1" marks a local (non-Attica) station.
 String stationCategory(String name,String tags){
  String n=normText(name),t=normText(tags==null?"":tags);
  String all=n+" "+t;
  if(all.contains("80s")||all.contains("80's")||all.contains("eighties"))return "80s";
  if(t.contains("sport")||n.contains("sport")||n.contains("αθλητ")||n.contains("bwin")
     ||n.contains("erasport")||n.contains("ερασπορ"))return "Αθλητικά";
  if(t.contains("news")||t.contains("talk")||n.contains("ειδησ")||n.contains("ενημερ")
     ||n.contains("παραπολιτικ")||n.contains("real fm")||n.contains("σκαι")
     ||n.contains("skai")||n.contains("αθηνα 9")||n.contains("athina 9")
     ||n.contains("πρωτο προγραμμα")||n.contains("ert proto")||n.contains("focus fm")
     ||n.contains("talk"))return "Ειδήσεις";
  return "Μουσική";
 }
 String stationCoreKey(String name){
  // core name without radio/fm/web/live words and punctuation,
  // keeping any frequency so regional variants stay separate
  String n=normText(name).replaceAll("[^a-z0-9α-ω. ]"," ");
  StringBuilder sb=new StringBuilder();
  for(String w:n.split("\\s+")){
   if(w.isEmpty()||w.equals("radio")||w.equals("fm")||w.equals("web")
      ||w.equals("live")||w.equals("ραδιο")||w.equals("ραδιοφωνο"))continue;
   sb.append(w);
  }
  return sb.toString();
 }
 boolean stationsLoading=false;
 // v7.8 pinned stations: always in the list, survive source
 // changes. Field[6]="pin" marks them (removable by the user,
 // see hiddenPinned). Streams verified live 16/12/2026.
 List<String[]> pinnedStations(){
  List<String[]> pinned=new ArrayList<>();
  pinned.add(new String[]{"Sfera 102.2","https://sfera.live24.gr/sfera4132","","https://sfera.gr/","Μουσική","","pin"});
  pinned.add(new String[]{"80s · 1st Greek 80s","https://stream.newageradio.gr/listen/80s/radio.mp3","https://newageradio.gr/80s_1024x1024.png","https://newageradio.gr/","80s","","pin"});
  pinned.add(new String[]{"80s · Blue Space 107.2","https://sp1.19cloudsnetwork.gr/8008/stream","https://bluespaceradio.com/wp-content/uploads/2022/03/LOGO.fw_.png","https://bluespaceradio.com/","80s","","pin"});
  pinned.add(new String[]{"80s · Fun Radio 104.3","https://solid9.streamupsolutions.com/proxy/wpgqrttp?mp=/stream","https://i.postimg.cc/HkLbgCJ6/FUN1043-upload-ready.jpg","https://www.funfm.gr/","80s","","pin"});
  // v7.8 from the user's screenshots (Sfera/Easy/Arion families)
  pinned.add(new String[]{"Sfera 94.4","http://netradio.live24.gr/sfera941nauplio","http://resources.live24.gr/resources/images/stations/29aecd11-c6bd-4c2e-bf0e-054390151602.png","http://www.sferaradio.gr/","Μουσική","1","pin"});
  pinned.add(new String[]{"Sfera 96.6","http://stream.radiojar.com/mg2vq26eewzuv","","https://sferafm.gr/","Μουσική","1","pin"});
  pinned.add(new String[]{"Sfera 98.7","https://i5.streams.ovh:2200/ssl/web100?mp=/stream","https://www.sfera987.gr/wp-content/uploads/2020/03/SFERA-RADIO_HRAKLEIO-150x150.png","https://www.sfera987.gr/","Μουσική","1","pin"});
  pinned.add(new String[]{"Sfera 98.9","http://stream-mp3aac.live24.gr/sfera989","","https://www.sfera989.gr/","Μουσική","1","pin"});
  pinned.add(new String[]{"Easy 80s","https://n32a-eu.rcs.revma.com/wvt5ty5r4a0uv","https://api.soundis.gr/resized/streams/2024/01/09/1easy-80s_4ad3b3a8e96832fac2880542307b45f5.jpg?w=120&h=120&c=1","https://www.soundis.gr/","80s","","pin"});
  pinned.add(new String[]{"Easy Classic","https://n21a-eu.rcs.revma.com/y318r45r4a0uv","https://api.soundis.gr/resized/streams/2024/01/09/5easy-classic_a6507fd46c05644626f82eac6307f887.jpg?w=120&h=120&c=1","https://www.soundis.gr/","80s","","pin"});
  pinned.add(new String[]{"Easy 97.2","https://easy972.live24.gr/easy972","https://resources.live24.gr/resources/images/stations/3bd13d11-b2c8-43c4-b335-36fe7c7dc357.png","https://www.soundis.gr/","Μουσική","","pin"});
  pinned.add(new String[]{"Arion Laikos","https://ice2.onestreaming.com/arionlaikos","https://www.arionradio.com/_img/logos/arionlaikos.png","https://www.arionradio.com/","Λαϊκά","","pin"});
  pinned.add(new String[]{"Arion Στιγμές","https://ice2.onestreaming.com/arionstigmes","https://cdn.e-radio.gr/logos/gr/big/arionstigmes.png","https://www.arionradio.com/","Μουσική","","pin"});
  pinned.add(new String[]{"Arion Radio","https://ice.onestreaming.com/arion","https://cdn.e-radio.gr/logos/gr/big/arionradio.png","https://www.arionradio.com/","Μουσική","","pin"});
  pinned.add(new String[]{"Arion Kids","https://ice2.onestreaming.com/arionkids","https://cdn.e-radio.gr/logos/gr/big/arionkids.png","https://www.arionradio.com/","Μουσική","","pin"});
  pinned.add(new String[]{"Arion Christmas","https://ice2.onestreaming.com/arionchristmas","","https://www.arionradio.com/","Μουσική","","pin"});
  return pinned;
 }

 // v7.69 (user 24/12): Iraklio Web Radio is NOT pinned and
 // sits after the middle of the station list, never first.
 // Favourites still come first; this station is moved after
 // the middle even if favourited (it stays in Αγαπημένα).
 String[] iraklioStation(){return new String[]{"Iraklio Web Radio","kick:irakliowebradio2","https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiI-fAWfquLgYBWLemy_74Ve01z4UCs76GyX0hLl9USYGUuNoFc88Dymt2_427MorINmRePE6D0uj9TO4vsS1kyID8L9togIAlG0GXIcZJE4M-LxTAKIPLdAEnI5hSfmBJeutuUPXxgsZlx5E-kbCdXn8Cl4KQ513sFS-fCMVytzynlUyiBx8Tgwpoy1ZA/s280/IWE.jpg","https://irakliowebradiogr.blogspot.com/","80s",""};}
 List<String[]> placeIraklioAfterMiddle(List<String[]> list){
  String[] found=null;
  List<String[]> out=new ArrayList<>();
  for(String[] st:list){
   if(stationCoreKey(st[0]).startsWith("iraklio")){
    if(found==null)found=st;
   }else out.add(st);}
  if(found==null)found=iraklioStation();
  // normalise: canonical stream/logo, keep user category
  String[] ira=iraklioStation();
  if(found.length>4&&!found[4].isEmpty())ira[4]=found[4];
  int pos=out.size()/2+1;
  if(pos<1)pos=Math.min(1,out.size());
  if(pos>out.size())pos=out.size();
  out.add(pos,ira);
  return out;}
 boolean isPinnedStation(String[] st){
  if(st.length>6&&st[6].equals("pin"))return true;
  for(String[] pn:pinnedStations())if(pn[0].equals(st[0]))return true;
  return false;
 }
 // v7.8 user-removed pinned stations (persisted, reversible
 // from Settings «Επαναφορά καρφωμένων σταθμών»)
 Set<String> hiddenPinned(){
  Set<String> out=new HashSet<>();
  try{JSONArray a=new JSONArray(sp.getString("radioHiddenPinned78","[]"));
   for(int i=0;i<a.length();i++){String x=a.optString(i,"");if(!x.isEmpty())out.add(x);}
  }catch(Exception e){}
  return out;
 }
 void saveHiddenPinned(Set<String> set){
  JSONArray a=new JSONArray();for(String x:set)a.put(x);
  sp.edit().putString("radioHiddenPinned78",a.toString()).apply();
 }
 void hidePinnedStation(String[] st){
  Set<String> h=hiddenPinned();h.add(normText(st[0]));saveHiddenPinned(h);
  // also drop any persisted favourite copy so it cannot reappear
  persistFavStation(st,false);
  Set<String> favs=radioFavs();
  if(favs.remove(st[0])){
   StringBuilder sb=new StringBuilder();
   for(String x:favs){if(sb.length()>0)sb.append("\n");sb.append(x);}
   sp.edit().putString("radioFavs",sb.toString()).apply();
  }
  boolean wasCurrent=stations.size()>stationIdx&&stations.get(stationIdx)[0].equals(st[0]);
  stations.removeIf(x->normText(x[0]).equals(normText(st[0])));
  if(wasCurrent&&radioPlaying)stopRadio();
  if(stationIdx>=stations.size())stationIdx=Math.max(0,stations.size()-1);
  radioNowTitle="";radioDiag="";
  updateRadioUi();
 }
 void restorePinnedStations(){
  saveHiddenPinned(new HashSet<>());
  stations=new ArrayList<>();stationsLoading=false;
  loadStations();
  Toast.makeText(this,"📌 Οι καρφωμένοι σταθμοί επανήλθαν",Toast.LENGTH_LONG).show();
 }
 void loadStations(){
  if(radioPanel==null||stationsLoading||!stations.isEmpty()){updateRadioUi();return;}
  stationsLoading=true;
  new Thread(()->{
   List<String[]> out=new ArrayList<>();
   String j=fetch("https://de1.api.radio-browser.info/json/stations/bycountrycodeexact/GR?limit=1000&order=clickcount&reverse=true&hidebroken=true");
   try{
    JSONArray a=new JSONArray(j);
    // v7.5 robust dedupe: exact normalised name, same stream
    // host+path, same non-generic mount path on another host
    // (e.g. sfera.live24.gr/sfera4132 vs netradio.live24.gr/sfera4132),
    // and same core name+frequency ("Radio Sfera" vs "Sfera 102.2"
    // only merges when the frequency matches or one has none).
    Set<String> seenName=new HashSet<>(),seenUrl=new HashSet<>(),
      seenMount=new HashSet<>(),seenCore=new HashSet<>();
    for(int i=0;i<a.length()&&out.size()<220;i++){
     JSONObject o=a.getJSONObject(i);
     String name=o.optString("name","").trim();
     String url=o.optString("url_resolved",o.optString("url","")).trim();
     String fav=o.optString("favicon","").trim();
     String home=o.optString("homepage","").trim();
     String codec=o.optString("codec","").toUpperCase(Locale.ROOT);
     String tags=o.optString("tags","");
     String state=o.optString("state","");
     String low=url.toLowerCase(Locale.ROOT);
     if(name.isEmpty()||!url.startsWith("http"))continue;
     if(o.optInt("lastcheckok",0)!=1||o.optInt("hls",0)!=0)continue;
     // directory stations MP3 only - raw AAC streams do not play
     // through MediaPlayer on the Mi Box (Sfera pinned exception)
     if(!codec.contains("MP3"))continue;
     if(low.contains(".flac")||low.contains(".ogg")||low.contains(".m3u8")||low.contains(".pls"))continue;
     if(low.contains("rj-tok="))continue;
     String nk=normText(name).replaceAll("\\s+"," ");
     String urlKey=low.replaceFirst("^https?://(www\\.)?","").replaceAll("\\?.*$","")
       .replaceAll("/+$","");
     String mount="";
     try{String path=new URL(url).getPath().toLowerCase(Locale.ROOT);
      if(path.length()>3&&!path.equals("/stream")&&!path.equals("/live")
         &&!path.endsWith("/radio.mp3")&&!path.endsWith("/stream.mp3"))mount=path;
     }catch(Exception e){}
     String core=stationCoreKey(name);
     java.util.regex.Matcher fm=java.util.regex.Pattern
       .compile("(\\d{2,3}[.,]\\d)").matcher(name);
     String freq=fm.find()?fm.group(1).replace(",","."):"";
     String coreKey=core.length()>=4?core+"|"+freq:"";
     String coreNoFreq=core.length()>=4?core+"|":"";
     if(seenName.contains(nk)||seenUrl.contains(urlKey))continue;
     if(!mount.isEmpty()&&seenMount.contains(mount))continue;
     if(!coreKey.isEmpty()&&(seenCore.contains(coreKey)
        ||(!freq.isEmpty()&&seenCore.contains(coreNoFreq))))continue;
     seenName.add(nk);seenUrl.add(urlKey);
     if(!mount.isEmpty())seenMount.add(mount);
     if(!coreKey.isEmpty())seenCore.add(coreKey);
     String stN=normText(state);
     boolean local=!stN.isEmpty()&&!stN.contains("attica")&&!stN.contains("αττικ")
       &&!stN.contains("athens")&&!stN.contains("αθην");
     out.add(new String[]{name,url,fav,home,stationCategory(name,tags),local?"1":""});
    }
   }catch(Exception e){}
   // v7.1 pinned: Sfera 102.2 (favourite, https AAC verified live)
   // + 3 good Greek 80s stations (streams verified live 16/12).
   // They sit at the front (after favourites); duplicates from the
   // directory are dropped. v7.4 total 200 Greek stations (was 80).
   {
    // v7.8 pinned (incl. Sfera/Easy/Arion families) minus the
    // ones the user removed; directory duplicates of pinned
    // stations are dropped by name or same stream mount.
    Set<String> hidden=hiddenPinned();
    List<String[]> pinned=new ArrayList<>();
    for(String[] pn:pinnedStations())
     if(!hidden.contains(normText(pn[0])))pinned.add(pn);
    Set<String> pinNames=new HashSet<>();
    for(String[] pn:pinnedStations())pinNames.add(normText(pn[0]));
    List<String[]> merged=new ArrayList<>(pinned);
    Set<String> pinMounts=new HashSet<>();
    for(String[] pn:pinnedStations())try{
     String path=new URL(pn[1]).getPath().toLowerCase(Locale.ROOT);
     if(path.length()>3&&!path.equals("/stream")&&!path.equals("/live"))pinMounts.add(path);
    }catch(Exception e){}
    int cap=200+pinned.size();
    for(String[] st:out){
     String nk=normText(st[0]);
     if(pinNames.contains(nk))continue;
     if(hidden.contains(nk))continue;
     // same mount as a pinned station = same station, drop it
     try{if(pinMounts.contains(new URL(st[1]).getPath().toLowerCase(Locale.ROOT)))continue;}catch(Exception e){}
     if(nk.equals("sfera")||stationCoreKey(st[0]).equals("sfera102.2"))continue;
     if(stationCoreKey(st[0]).startsWith("iraklio"))continue;
     if(nk.startsWith("80s")&&merged.size()<8)continue;
     merged.add(st);
     if(merged.size()>=cap)break;
    }
    out=merged;
   }
   if(out.size()<=4){
    out.add(new String[]{"ΕΡΤ Πρώτο Πρόγραμμα","https://radiostreaming.ert.gr/ert-proto","https://resources.live24.gr/resources/images/stations/d2ce0820-9d07-48a2-80d8-4e15c0448d96.png","https://www.ertecho.gr/","Ειδήσεις",""});
    out.add(new String[]{"ΕΡΤ Δεύτερο Πρόγραμμα","https://radiostreaming.ert.gr/ert-deftero","https://resources.live24.gr/resources/images/stations/d2ce0820-9d07-48a2-80d8-4e15c0448d96.png","https://www.ertecho.gr/","Ειδήσεις",""});
    out.add(new String[]{"Αθήνα 9.84","https://athina984.live24.gr/athina984","https://resources.live24.gr/resources/images/stations/10138d0b-ce3f-4eee-8f8c-11ea5b92500e.jpg","https://athina984.gr/","Ειδήσεις",""});
    out.add(new String[]{"Galaxy 92","https://netradio.live24.gr/galaxy9292","https://resources.live24.gr/resources/images/stations/e0031951-d236-4811-8bf5-d09f0235e9b0.jpg","https://www.galaxy92.gr/","Μουσική",""});
   }
   // v7.6 favourites never disappear + user category assignments
   out=mergeFavStations(out);
   applyCatAssignments(out);
   final List<String[]> fin=out;
   // favourites first, keeping popularity order inside each group
   Set<String> favs=radioFavs();
   List<String[]> sorted=new ArrayList<>();
   for(String[] st:fin)if(favs.contains(st[0]))sorted.add(st);
   for(String[] st:fin)if(!favs.contains(st[0]))sorted.add(st);
   final List<String[]> sfin=placeIraklioAfterMiddle(sorted);
   runOnUiThread(()->{
    stationsLoading=false;stations=sfin;
    // default = last station listened to (by name, survives list changes)
    String last=sp.getString("radioLast","");
    stationIdx=0;
    for(int i=0;i<stations.size();i++)if(stations.get(i)[0].equals(last)){stationIdx=i;break;}
    updateRadioUi();startNowLoop();
    if(!stations.isEmpty())fetchNowPlaying(stations.get(stationIdx));
   });
  }).start();
 }

 // ===== v7.6 custom categories / persisted favourites =====
 interface TextPick{void onText(String s);}
 List<String> customCats(){
  List<String> out=new ArrayList<>();
  try{JSONArray a=new JSONArray(sp.getString("radioCustomCats76","[]"));
   for(int i=0;i<a.length();i++){String x=a.optString(i,"").trim();if(!x.isEmpty()&&!out.contains(x))out.add(x);}
  }catch(Exception e){}
  return out;
 }
 void saveCustomCats(List<String> cats){
  JSONArray a=new JSONArray();for(String x:cats)a.put(x);
  sp.edit().putString("radioCustomCats76",a.toString()).apply();
 }
 JSONObject catAssignMap(){
  try{return new JSONObject(sp.getString("radioCatAssign76","{}"));}
  catch(Exception e){return new JSONObject();}
 }
 void saveCatAssign(JSONObject o){sp.edit().putString("radioCatAssign76",o.toString()).apply();}
 String stationKey(String[] st){return normText(st[0]);}
 void applyCatAssignments(List<String[]> list){
  JSONObject m=catAssignMap();
  for(String[] st:list){
   String c=m.optString(stationKey(st),"");
   if(!c.isEmpty()&&st.length>4)st[4]=c;
  }
 }
 void assignStationCategory(String[] st,String cat){
  JSONObject m=catAssignMap();
  try{m.put(stationKey(st),cat);}catch(Exception e){}
  saveCatAssign(m);
  if(st.length>4)st[4]=cat;
  // keep persisted favourite copy in sync too
  if(radioFavs().contains(st[0]))persistFavStation(st,true);
 }
 List<String> allRadioCats(){
  List<String> out=new ArrayList<>(Arrays.asList(
   "Όλα","❤️ Αγαπημένα","Ειδήσεις","Αθλητικά","Μουσική","80s","Λαϊκά","Τοπικά"));
  for(String c:customCats())if(!out.contains(c))out.add(c);
  return out;
 }
 int catCount(String cat,Set<String> favs){
  int n=0;
  for(String[] st:stations){
   if(cat.equals("Όλα"))n++;
   else if(cat.equals("❤️ Αγαπημένα")){if(favs.contains(st[0]))n++;}
   else if(cat.equals("Τοπικά")){if((st.length>5&&st[5].equals("1"))||(st.length>4&&st[4].equals("Τοπικά")))n++;}
   else if(st.length>4&&st[4].equals(cat))n++;
  }
  return n;
 }
 // Favourites persisted FULLY (name/url/logo/home/category/local)
 // so they never disappear when the source list changes.
 void persistFavStation(String[] st,boolean add){
  try{
   JSONArray a=new JSONArray(sp.getString("radioFavStations76","[]"));
   JSONArray out=new JSONArray();
   for(int i=0;i<a.length();i++){
    JSONArray r=a.optJSONArray(i);
    if(r!=null&&!normText(r.optString(0,"")).equals(stationKey(st)))out.put(r);
   }
   if(add){JSONArray r=new JSONArray();
    for(int i=0;i<7;i++)r.put(i<st.length&&st[i]!=null?st[i]:"");
    out.put(r);}
   sp.edit().putString("radioFavStations76",out.toString()).apply();
  }catch(Exception e){}
 }
 List<String[]> loadFavStations(){
  List<String[]> out=new ArrayList<>();
  try{JSONArray a=new JSONArray(sp.getString("radioFavStations76","[]"));
   for(int i=0;i<a.length();i++){JSONArray r=a.optJSONArray(i);if(r==null)continue;
    String[] st=new String[7];
    for(int j=0;j<7;j++)st[j]=r.optString(j,"");
    if(!st[0].isEmpty()&&!st[1].isEmpty())out.add(st);}
  }catch(Exception e){}
  return out;
 }
 // merge persisted favourites back; missing-from-source ones get
 // field[6]="1" (shown with ⚠, may not play - never silently gone)
 List<String[]> mergeFavStations(List<String[]> out){
  Set<String> have=new HashSet<>();
  for(String[] st:out)have.add(normText(st[0]));
  Set<String> hidden=hiddenPinned();
  for(String[] fav:loadFavStations()){
   if(hidden.contains(normText(fav[0])))continue;
   if(have.contains(normText(fav[0])))continue;
   String[] st=Arrays.copyOf(fav,7);st[6]="1";
   out.add(st);have.add(normText(st[0]));
  }
  return out;
 }
 void showTextInput(String title,String hint,String initial,TextPick pick){
  Dialog d=glassDialog();
  LinearLayout root=panelRootCompact();
  TextView t=tv(title,22,true,panelFg());t.setPadding(dp(6),dp(4),dp(6),dp(8));root.addView(t);
  EditText e=new EditText(this);e.setText(initial);e.setHint(hint);
  e.setTextSize(22);e.setTextColor(panelFg());e.setHintTextColor(panelMuted());
  e.setSingleLine(true);e.setPadding(dp(18),dp(14),dp(18),dp(14));
  GradientDrawable eg=dark?grad(new int[]{Color.argb(150,16,30,58),Color.argb(140,10,22,46)},20)
   :grad(new int[]{Color.argb(235,255,255,255),Color.argb(225,238,246,255)},20);
  eg.setStroke(2,Color.WHITE);e.setBackground(eg);
  root.addView(e,new LinearLayout.LayoutParams(-1,dp(64)));
  Button save=panelButton(title.contains("Αναζήτηση")?"🔍 Αναζήτηση":"Αποθήκευση",v->{
   String x=e.getText().toString().trim();d.dismiss();pick.onText(x);});
  root.addView(panelFooter(d,save));
  showPanel(d,root);
  e.postDelayed(()->{e.requestFocus();e.setSelection(e.getText().length());
   try{android.view.inputmethod.InputMethodManager imm=
    (android.view.inputmethod.InputMethodManager)getSystemService(INPUT_METHOD_SERVICE);
    imm.showSoftInput(e,android.view.inputmethod.InputMethodManager.SHOW_IMPLICIT);
   }catch(Exception ex){}},150);
 }
 // ===== v7.6 now-playing from the SAME connection =====
 // Root cause of missing song title in v7.5: fetchNowPlaying was
 // blocked while playing (v7.4 live24 single-connection fix) and
 // diagnostics overwrote the title line. Fix: ONE upstream
 // connection with Icy-MetaData:1 through a tiny local proxy that
 // strips metadata blocks (parsing StreamTitle) and serves clean
 // audio to MediaPlayer / Sfera decoder on 127.0.0.1. No second
 // connection to the station, title updates on song change.
 String cleanStreamTitle(String t){
  if(t==null)return "";
  t=t.replaceAll("[\\r\\n]+"," - ").replaceAll("\\s+"," ").trim();
  t=t.replaceAll("^[-–— ]+","").replaceAll("[-–— ]+$","");
  return t;
 }
 void setNowTitle(final String title,final String stationName){
  final String clean=cleanStreamTitle(title);
  if(clean.isEmpty())return;
  runOnUiThread(()->{
   if(!stations.isEmpty()&&stations.get(stationIdx)[0].equals(stationName)
      &&!clean.equals(radioNowTitle)){radioNowTitle=clean;updateRadioUi();}
  });
 }
 void stopRadioProxy(){
  try{if(proxyServer!=null)proxyServer.close();}catch(Exception e){}
  proxyServer=null;
  try{if(proxyClient!=null)proxyClient.close();}catch(Exception e){}
  proxyClient=null;
  try{if(proxyUp!=null)proxyUp.disconnect();}catch(Exception e){}
  proxyUp=null;
 }
 String startRadioProxy(final String[] st,final int playGen){
  stopRadioProxy();
  try{
   final ServerSocket ss=new ServerSocket();
   ss.bind(new InetSocketAddress("127.0.0.1",0));
   proxyServer=ss;
   Thread t=new Thread(()->{
    while(radioPlaying&&playGen==radioPlayGen&&!ss.isClosed()){
     Socket cl=null;
     try{cl=ss.accept();proxyClient=cl;handleProxyClient(cl,st,playGen);}
     catch(Exception e){}
     finally{try{if(cl!=null)cl.close();}catch(Exception e){}
      if(proxyClient==cl)proxyClient=null;}
    }
   });
   t.setDaemon(true);t.start();
   return "http://127.0.0.1:"+ss.getLocalPort()+"/stream";
  }catch(Exception e){return null;}
 }
 void handleProxyClient(Socket cl,String[] st,int playGen)throws Exception{
  cl.setSoTimeout(8000);
  InputStream cin=cl.getInputStream();
  // read request headers
  int matched=0;long t0=System.currentTimeMillis();
  while(matched<4&&System.currentTimeMillis()-t0<8000){
   int b=cin.read();if(b<0)return;
   if((matched==0||matched==2)&&b=='\r')matched++;
   else if((matched==1||matched==3)&&b=='\n')matched++;
   else matched=(b=='\r')?1:0;
  }
  // upstream, following redirects manually (http<->https too)
  String url=st[1];HttpURLConnection c=null;int code=0;
  for(int hop=0;hop<6;hop++){
   c=(HttpURLConnection)new URL(url).openConnection();proxyUp=c;
   c.setConnectTimeout(10000);c.setReadTimeout(20000);
   c.setInstanceFollowRedirects(false);
   c.setRequestProperty("Icy-MetaData","1");
   c.setRequestProperty("User-Agent","Mozilla/5.0");
   c.setRequestProperty("Accept","*/*");
   code=c.getResponseCode();
   if(code==301||code==302||code==303||code==307||code==308){
    String loc=c.getHeaderField("Location");
    c.disconnect();if(loc==null||loc.isEmpty())return;
    url=new URL(new URL(url),loc).toString();continue;
   }
   break;
  }
  if(c==null||code>=400)return;
  int metaint=0;
  try{metaint=Integer.parseInt(c.getHeaderField("icy-metaint"));}catch(Exception e){}
  String ctype=c.getContentType();
  if(ctype==null||ctype.isEmpty())ctype="audio/mpeg";
  OutputStream out=new BufferedOutputStream(cl.getOutputStream(),65536);
  String head="HTTP/1.1 200 OK\r\nContent-Type: "+ctype
   +"\r\nConnection: close\r\nCache-Control: no-cache\r\n\r\n";
  out.write(head.getBytes("UTF-8"));out.flush();
  InputStream in=new BufferedInputStream(c.getInputStream(),65536);
  byte[] buf=new byte[16384];
  try{
   if(metaint<=0){
    int n;while(radioPlaying&&playGen==radioPlayGen&&(n=in.read(buf))>0){
     out.write(buf,0,n);out.flush();}
   }else{
    while(radioPlaying&&playGen==radioPlayGen){
     int left=metaint;
     while(left>0){
      int n=in.read(buf,0,Math.min(buf.length,left));
      if(n<0)return;
      out.write(buf,0,n);left-=n;
     }
     out.flush();
     int len=in.read();if(len<0)return;len*=16;
     if(len>0){
      byte[] meta=new byte[len];int got=0;
      while(got<len){int n=in.read(meta,got,len-got);if(n<0)return;got+=n;}
      String m=new String(meta,"UTF-8");
      int a=m.indexOf("StreamTitle='");
      if(a>=0){int b=m.indexOf("';",a+13);
       if(b>a)setNowTitle(m.substring(a+13,b),st[0]);}
     }
    }
   }
  }finally{
   try{out.flush();}catch(Exception e){}
   try{c.disconnect();}catch(Exception e){}
   if(proxyUp==c)proxyUp=null;
  }
 }
 Set<String> radioFavs(){
  Set<String> out=new HashSet<>();
  String raw=sp.getString("radioFavs","");
  if(raw!=null&&!raw.isEmpty())for(String x:raw.split("\n"))if(!x.isEmpty())out.add(x);
  return out;
 }
 void toggleFav(){
  if(stations.isEmpty())return;
  String name=stations.get(stationIdx)[0];
  Set<String> favs=radioFavs();
  boolean nowFav;
  if(favs.contains(name)){favs.remove(name);nowFav=false;}else{favs.add(name);nowFav=true;}
  StringBuilder sb=new StringBuilder();
  for(String x:favs){if(sb.length()>0)sb.append("\n");sb.append(x);}
  sp.edit().putString("radioFavs",sb.toString()).apply();
  persistFavStation(stations.get(stationIdx),nowFav);
  Toast.makeText(this,nowFav?"❤️ Αγαπημένος: "+name:"Αφαιρέθηκε από αγαπημένους: "+name,Toast.LENGTH_SHORT).show();
  resortStations();updateRadioUi();
 }
 void resortStations(){
  if(stations.isEmpty())return;
  String cur=stations.get(stationIdx)[0];
  Set<String> favs=radioFavs();
  List<String[]> sorted=new ArrayList<>();
  for(String[] st:stations)if(favs.contains(st[0]))sorted.add(st);
  for(String[] st:stations)if(!favs.contains(st[0]))sorted.add(st);
  stations=placeIraklioAfterMiddle(sorted);
  for(int i=0;i<stations.size();i++)if(stations.get(i)[0].equals(cur)){stationIdx=i;break;}
 }

 // v7.6 category flows (create / assign / rename / delete)
 void createCategoryFlow(final String[] st,final Runnable after){
  showTextInput("➕ Νέα κατηγορία","π.χ. Λαϊκά","",name->{
   if(name.isEmpty()){Toast.makeText(this,"Δεν γράψατε όνομα κατηγορίας",Toast.LENGTH_SHORT).show();return;}
   List<String> cats=customCats();
   if(allRadioCats().contains(name)){
    Toast.makeText(this,"Η κατηγορία «"+name+"» υπάρχει ήδη",Toast.LENGTH_SHORT).show();
   }else{cats.add(name);saveCustomCats(cats);
    Toast.makeText(this,"➕ Κατηγορία: "+name,Toast.LENGTH_SHORT).show();}
   if(st!=null)assignStationCategory(st,name);
   if(after!=null)after.run();
  });
 }
 void stationCategoryFlow(final String[] st,final Runnable after){
  List<String> opts=new ArrayList<>(Arrays.asList(
   "Ειδήσεις","Αθλητικά","Μουσική","80s","Λαϊκά","Τοπικά"));
  for(String c:customCats())if(!opts.contains(c))opts.add(c);
  opts.add("➕ Νέα κατηγορία…");
  String[] items=opts.toArray(new String[0]);
  for(int i=0;i<items.length;i++)
   if(st.length>4&&items[i].equals(st[4]))items[i]="✓ "+items[i];
  showList("🏷 Κατηγορία για «"+st[0]+"»",items,w->{
   if(w==opts.size()-1)createCategoryFlow(st,after);
   else{assignStationCategory(st,opts.get(w));
    Toast.makeText(this,"🏷 "+st[0]+" → "+opts.get(w),Toast.LENGTH_SHORT).show();
    if(after!=null)after.run();}
  });
 }
 void stationOptionsFlow(final String[] st,final Runnable after){
  boolean fav=radioFavs().contains(st[0]);
  boolean pin=isPinnedStation(st);
  List<String> opts=new ArrayList<>(Arrays.asList(
   (fav?"💔 Αφαίρεση από αγαπημένους":"❤️ Αγαπημένος"),
   "🏷 Αλλαγή κατηγορίας…","➕ Νέα κατηγορία για αυτόν τον σταθμό…"));
  if(pin)opts.add("📌 Αφαίρεση από τη λίστα…");
  String[] items=opts.toArray(new String[0]);
  showList(st[0],items,w->{
   if(w==0){
    // toggle favourite for THIS station (not just current)
    Set<String> favs=radioFavs();boolean now;
    if(favs.contains(st[0])){favs.remove(st[0]);now=false;}
    else{favs.add(st[0]);now=true;}
    StringBuilder sb=new StringBuilder();
    for(String x:favs){if(sb.length()>0)sb.append("\n");sb.append(x);}
    sp.edit().putString("radioFavs",sb.toString()).apply();
    persistFavStation(st,now);
    resortStations();updateRadioUi();
    Toast.makeText(this,now?"❤️ Αγαπημένος: "+st[0]:"Αφαιρέθηκε: "+st[0],Toast.LENGTH_SHORT).show();
    if(after!=null)after.run();
   }
   else if(w==1)stationCategoryFlow(st,after);
   else if(w==2)createCategoryFlow(st,after);
   else{
    // v7.8 remove a pinned station (reversible from Settings)
    showList("📌 Αφαίρεση «"+st[0]+"» από τη λίστα;",
     new String[]{"Ναι, αφαίρεσέ τον","Όχι, άστον"},ww->{
      if(ww==0){hidePinnedStation(st);
       Toast.makeText(this,"📌 Αφαιρέθηκε: "+st[0]
        +" (επαναφορά: ⚙ Ρυθμίσεις → Επαναφορά καρφωμένων σταθμών)",
        Toast.LENGTH_LONG).show();
       if(after!=null)after.run();}
     });
   }
  });
 }
 void customCategoryFlow(final String cat,final Runnable after){
  String[] items={"✏ Μετονομασία κατηγορίας…","🗑 Διαγραφή κατηγορίας"};
  showList("🏷 "+cat,items,w->{
   if(w==0)showTextInput("✏ Μετονομασία","Νέο όνομα",cat,name->{
    if(name.isEmpty()||name.equals(cat))return;
    if(allRadioCats().contains(name)){
     Toast.makeText(this,"Η κατηγορία «"+name+"» υπάρχει ήδη",Toast.LENGTH_SHORT).show();return;}
    List<String> cats=customCats();
    for(int i=0;i<cats.size();i++)if(cats.get(i).equals(cat))cats.set(i,name);
    saveCustomCats(cats);
    JSONObject m=catAssignMap();
    java.util.Iterator<String> it=m.keys();
    while(it.hasNext()){String k=it.next();
     if(m.optString(k,"").equals(cat))try{m.put(k,name);}catch(Exception e){}}
    saveCatAssign(m);
    for(String[] st:stations)if(st.length>4&&st[4].equals(cat))st[4]=name;
    if(after!=null)after.run();
   });
   else{
    List<String> cats=customCats();cats.remove(cat);saveCustomCats(cats);
    JSONObject m=catAssignMap();List<String> drop=new ArrayList<>();
    java.util.Iterator<String> it=m.keys();
    while(it.hasNext()){String k=it.next();
     if(m.optString(k,"").equals(cat))drop.add(k);}
    for(String k:drop)m.remove(k);
    saveCatAssign(m);
    for(String[] st:stations)if(st.length>4&&st[4].equals(cat))st[4]="Μουσική";
    Toast.makeText(this,"🗑 Διαγράφηκε η κατηγορία «"+cat+"»",Toast.LENGTH_SHORT).show();
    if(after!=null)after.run();
   }
  });
 }
 void showStationList(){
  if(stations.isEmpty()){loadStations();Toast.makeText(this,"Φόρτωση σταθμών…",Toast.LENGTH_SHORT).show();return;}
  resortStations();
  Dialog d=glassDialog();
  LinearLayout root=panelRoot("📻 Σταθμοί ("+stations.size()+")",
   "ΑΝΑΖΗΤΗΣΗ ΜΕ ΟΝΟΜΑ Ή ΑΡΙΘΜΟ · ΚΑΤΗΓΟΡΙΕΣ · ❤️ ΑΓΑΠΗΜΕΝΟΙ ΠΡΩΤΟΙ");
  EditText search=new EditText(this);
  search.setHint("🔍 Όνομα ή αριθμός σταθμού… (OK για πληκτρολόγιο)");
  search.setTextSize(19);search.setTextColor(panelFg());search.setHintTextColor(panelMuted());
  search.setSingleLine(true);search.setPadding(dp(16),dp(10),dp(16),dp(10));
  GradientDrawable sg=dark?grad(new int[]{Color.argb(150,16,30,58),Color.argb(140,10,22,46)},20)
   :grad(new int[]{Color.argb(235,255,255,255),Color.argb(225,238,246,255)},20);
  sg.setStroke(1,dark?Color.argb(90,190,220,255):Color.argb(110,120,160,210));
  search.setBackground(sg);search.setFocusable(false);search.setFocusableInTouchMode(false);
  LinearLayout.LayoutParams sep=new LinearLayout.LayoutParams(-1,dp(52));
  sep.setMargins(dp(4),dp(6),dp(4),dp(4));root.addView(search,sep);
  // v7.6 dynamic categories (+custom); list ALWAYS opens on Όλα
  final List<String> cats=new ArrayList<>(allRadioCats());
  final int[] selCat={0};
  // v7.67: categories wrap onto tidy rows, all visible in
  // full screen - none cut off at the right edge.
  LinearLayout catWrap=new LinearLayout(this);
  catWrap.setOrientation(LinearLayout.VERTICAL);
  catWrap.setPadding(dp(4),dp(4),dp(4),dp(2));root.addView(catWrap);
  TextView info=tv("",15,true,panelMuted());info.setPadding(dp(8),dp(2),dp(8),dp(4));
  root.addView(info);
  ScrollView sv=new ScrollView(this);sv.setFillViewport(true);
  LinearLayout list=new LinearLayout(this);list.setOrientation(LinearLayout.VERTICAL);
  list.setPadding(2,4,2,10);sv.addView(list);
  root.addView(sv,new LinearLayout.LayoutParams(-1,0,1));
  LinearLayout foot=panelFooter(d,null);root.addView(foot);
  Button closeBtn=null;
  for(int i=0;i<foot.getChildCount();i++)if(foot.getChildAt(i) instanceof Button)closeBtn=(Button)foot.getChildAt(i);
  if(closeBtn!=null)closeBtn.setFocusable(false);
  final Button fClose=closeBtn;
  final int[] zone={1},catCur={0},rowCur={0}; // cursor starts on Όλα
  for(int i=0;i<stations.size();i++)if(i==stationIdx)rowCur[0]=i;
  final List<View> rowViews=new ArrayList<>();final List<Integer> rows=new ArrayList<>();
  final Runnable[] rebuild=new Runnable[1];final Runnable[] paint=new Runnable[1];
  paint[0]=()->{
   sg.setStroke(zone[0]==0?4:1,zone[0]==0?Color.WHITE
     :(dark?Color.argb(90,190,220,255):Color.argb(110,120,160,210)));
   search.setBackground(sg);
   catWrap.removeAllViews();
   LinearLayout curCatRow=null;int usedCatW=0;
   int availCatW=getResources().getDisplayMetrics().widthPixels-dp(72);
   Set<String> favsPaint=radioFavs();
   for(int i=0;i<=cats.size();i++){
    boolean isNew=i==cats.size();
    String lab=isNew?"➕ Νέα":cats.get(i)+" ("+catCount(cats.get(i),favsPaint)+")";
    Button c=filterChip(lab,!isNew&&selCat[0]==i,zone[0]==1&&catCur[0]==i);
    c.setTextSize(15);c.setPadding(dp(10),dp(6),dp(10),dp(6));
    c.measure(View.MeasureSpec.UNSPECIFIED,View.MeasureSpec.UNSPECIFIED);
    int cw=c.getMeasuredWidth()+dp(6);
    if(curCatRow==null||usedCatW+cw>availCatW){
     curCatRow=row();catWrap.addView(curCatRow);usedCatW=0;}
    LinearLayout.LayoutParams cp=new LinearLayout.LayoutParams(-2,dp(42));
    cp.setMargins(0,0,dp(6),dp(6));curCatRow.addView(c,cp);usedCatW+=cw;
   }
   for(int i=0;i<rowViews.size();i++){
    View r=rowViews.get(i);boolean on=zone[0]==2&&i==rowCur[0];
    GradientDrawable g=on?(dark?grad(new int[]{alpha(darken(accent(),16),230),alpha(darken(accent(),74),220)},20)
     :grad(new int[]{Color.argb(250,255,255,255),Color.argb(240,214,234,255)},20))
     :grad(new int[]{Color.argb(0,0,0,0),Color.argb(0,0,0,0)},20);
    g.setStroke(on?3:0,Color.WHITE);r.setBackground(g);
    if(on){final View fr=r;sv.post(()->sv.smoothScrollTo(0,Math.max(0,fr.getTop()-dp(8))));}
   }
   if(fClose!=null){
    boolean on=zone[0]==3;
    GradientDrawable g=dark?grad(new int[]{on?alpha(darken(accent(),16),230):Color.argb(120,52,84,140),
     on?Color.argb(220,38,88,170):Color.argb(105,24,48,92)},24)
     :grad(new int[]{Color.argb(235,255,255,255),Color.argb(220,224,238,255)},24);
    g.setStroke(on?3:1,on?Color.WHITE:Color.argb(95,255,255,255));fClose.setBackground(g);
   }
  };
  rebuild[0]=()->{
   rows.clear();rowViews.clear();list.removeAllViews();
   Set<String> favs=radioFavs();
   String q=normText(search.getText().toString());
   boolean digits=!q.isEmpty()&&q.matches("\\d+");
   List<Integer> exact=new ArrayList<>(),rest=new ArrayList<>();
   for(int i=0;i<stations.size();i++){
    String[] st=stations.get(i);
    String cat=st.length>4?st[4]:"Μουσική";
    boolean local=st.length>5&&st[5].equals("1");
    String selName=cats.get(Math.min(selCat[0],cats.size()-1));
    if(selName.equals("❤️ Αγαπημένα")&&!favs.contains(st[0]))continue;
    if(selName.equals("Τοπικά")&&!local&&!cat.equals("Τοπικά"))continue;
    if(!selName.equals("Όλα")&&!selName.equals("❤️ Αγαπημένα")
       &&!selName.equals("Τοπικά")&&!cat.equals(selName))continue;
    if(!q.isEmpty()){
     boolean numMatch=String.valueOf(i+1).startsWith(q);
     boolean nameMatch=normText(st[0]).contains(q);
     if(digits){if(String.valueOf(i+1).equals(q))exact.add(i);
       else if(numMatch||nameMatch)rest.add(i);}
     else if(nameMatch)rest.add(i);
     continue;
    }
    rest.add(i);
   }
   rows.addAll(exact);rows.addAll(rest);
   if(rowCur[0]>=rows.size())rowCur[0]=Math.max(0,rows.size()-1);
   info.setText(cats.get(Math.min(selCat[0],cats.size()-1))+" · "+rows.size()+" σταθμοί · παρατεταμένο OK σε σταθμό: επιλογές"
     +(q.isEmpty()?"":" · αναζήτηση «"+search.getText().toString().trim()+"»"));
   if(rows.isEmpty()){
    TextView t=tv("Κανένας σταθμός με αυτά τα κριτήρια.",19,false,panelFg());
    t.setPadding(8,16,8,16);list.addView(t);
   }
   for(int ri=0;ri<rows.size();ri++){
    int i=rows.get(ri);String[] st=stations.get(i);
    LinearLayout card=row();card.setPadding(dp(14),dp(9),dp(14),dp(9));
    String label=(i+1)+". "+(favs.contains(st[0])?"❤️ ":"")
      +(radioPlaying&&i==stationIdx?"🔴 ":"")+st[0]
      +(st.length>6&&st[6].equals("1")?"  ⚠":"");
    TextView nm=tv(label,20,i==stationIdx,panelFg());
    nm.setMaxLines(1);nm.setEllipsize(TextUtils.TruncateAt.END);
    card.addView(nm,new LinearLayout.LayoutParams(0,-2,1));
    TextView ct=tv(st.length>4?st[4]:"",14,false,panelMuted());
    card.addView(ct);
    LinearLayout.LayoutParams cp=new LinearLayout.LayoutParams(-1,-2);
    cp.setMargins(0,dp(2),0,dp(2));list.addView(card,cp);rowViews.add(card);
   }
   paint[0].run();
  };
  search.addTextChangedListener(new TextWatcher(){
   public void beforeTextChanged(CharSequence a,int b,int c,int dd){}
   public void onTextChanged(CharSequence a,int b,int c,int dd){}
   public void afterTextChanged(Editable e){rowCur[0]=0;rebuild[0].run();}
  });
  rebuild[0].run();
  for(int i=0;i<rows.size();i++)if(rows.get(i)==stationIdx)rowCur[0]=i;
  paint[0].run();
  // after category changes: refresh chips, keep selection sane
  final Runnable afterCat=()->{
   String keep=cats.get(Math.min(selCat[0],cats.size()-1));
   cats.clear();cats.addAll(allRadioCats());
   int idx=cats.indexOf(keep);selCat[0]=idx>=0?idx:0;
   catCur[0]=Math.min(catCur[0],cats.size());
   rebuild[0].run();paint[0].run();
  };
  showPanelFull(d,root);
  final boolean[] okDown={false},longFired={false};
  final Handler longH=new Handler(Looper.getMainLooper());
  final Runnable[] longRun={null};
  d.setOnKeyListener((dialog,code,ev)->{
   if(ev.getAction()==KeyEvent.ACTION_DOWN){
    if(code==KeyEvent.KEYCODE_DPAD_LEFT||code==KeyEvent.KEYCODE_DPAD_RIGHT){
     if(zone[0]==1){int dir=code==KeyEvent.KEYCODE_DPAD_RIGHT?1:-1;
      catCur[0]=Math.max(0,Math.min(cats.size(),catCur[0]+dir));paint[0].run();return true;}
     if(zone[0]==0)return false; // cursor movement in search text
     return true;
    }
    if(code==KeyEvent.KEYCODE_DPAD_DOWN){
     if(zone[0]==0){zone[0]=1;search.setFocusable(false);
      try{android.view.inputmethod.InputMethodManager imm=
       (android.view.inputmethod.InputMethodManager)getSystemService(INPUT_METHOD_SERVICE);
       imm.hideSoftInputFromWindow(search.getWindowToken(),0);}catch(Exception e){}}
     else if(zone[0]==1)zone[0]=2;
     else if(zone[0]==2){if(rowCur[0]<rows.size()-1)rowCur[0]++;else zone[0]=3;}
     paint[0].run();return true;
    }
    if(code==KeyEvent.KEYCODE_DPAD_UP){
     if(zone[0]==3)zone[0]=rows.isEmpty()?1:2;
     else if(zone[0]==2){if(rowCur[0]>0)rowCur[0]--;else zone[0]=1;}
     else if(zone[0]==1)zone[0]=0;
     paint[0].run();return true;
    }
    if(code==KeyEvent.KEYCODE_BACK){d.dismiss();return true;}
    if(code==KeyEvent.KEYCODE_DPAD_CENTER||code==KeyEvent.KEYCODE_ENTER){
     if(ev.getRepeatCount()==0){okDown[0]=true;longFired[0]=false;
      // v7.6 long OK: station options / custom category options
      longRun[0]=()->{
       if(!okDown[0])return;longFired[0]=true;
       if(zone[0]==2&&!rows.isEmpty())
        stationOptionsFlow(stations.get(rows.get(rowCur[0])),afterCat);
       else if(zone[0]==1&&catCur[0]<cats.size()
          &&customCats().contains(cats.get(catCur[0])))
        customCategoryFlow(cats.get(catCur[0]),afterCat);
      };
      longH.postDelayed(longRun[0],650);
     }
     return true;
    }
   }
   if(ev.getAction()==KeyEvent.ACTION_UP
      &&(code==KeyEvent.KEYCODE_DPAD_CENTER||code==KeyEvent.KEYCODE_ENTER)&&okDown[0]){
    okDown[0]=false;
    if(longRun[0]!=null)longH.removeCallbacks(longRun[0]);
    if(longFired[0]){longFired[0]=false;return true;}
    if(zone[0]==0){
     search.setFocusable(true);search.setFocusableInTouchMode(true);search.requestFocus();
     search.postDelayed(()->{try{android.view.inputmethod.InputMethodManager imm=
      (android.view.inputmethod.InputMethodManager)getSystemService(INPUT_METHOD_SERVICE);
      imm.showSoftInput(search,android.view.inputmethod.InputMethodManager.SHOW_IMPLICIT);
      }catch(Exception e){}},120);
    }
    else if(zone[0]==1){
     if(catCur[0]>=cats.size())createCategoryFlow(null,afterCat);
     else{selCat[0]=catCur[0];rowCur[0]=0;rebuild[0].run();}
    }
    else if(zone[0]==2&&!rows.isEmpty()){
     stationIdx=rows.get(rowCur[0]);radioNowTitle="";radioDiag="";radioFailStreak=0;
     sp.edit().putString("radioLast",stations.get(stationIdx)[0]).apply();
     d.dismiss();updateRadioUi();playRadio();
    }
    else if(zone[0]==3)d.dismiss();
    return true;
   }
   return false;
  });
 }
 String sleepLabel(){
  if(sleepUntilMs<=0)return "🌙";
  long left=sleepUntilMs-System.currentTimeMillis();
  if(left<=0)return "🌙";
  return "🌙"+Math.max(1,(left+59999)/60000)+"′";
 }
 void showSleepMenu(){
  final int[] mins={0,15,30,45,60,90};
  String[] items={"🌙 Απενεργοποιημένο","15 λεπτά","30 λεπτά","45 λεπτά","60 λεπτά","90 λεπτά"};
  showList("🌙 Sleep timer — σταματά το ράδιο μετά από:",items,w->{
   if(sleepRun!=null)sleepHandler.removeCallbacks(sleepRun);
   if(mins[w]==0){sleepUntilMs=0;sleepRun=null;
    Toast.makeText(this,"🌙 Sleep timer: OFF",Toast.LENGTH_SHORT).show();}
   else{
    sleepUntilMs=System.currentTimeMillis()+mins[w]*60000L;
    sleepRun=()->{sleepUntilMs=0;stopRadio();
     Toast.makeText(this,"🌙 Sleep timer: το ράδιο σταμάτησε",Toast.LENGTH_LONG).show();updateRadioUi();};
    sleepHandler.postDelayed(sleepRun,mins[w]*60000L);
    Toast.makeText(this,"🌙 Το ράδιο θα σταματήσει σε "+mins[w]+" λεπτά",Toast.LENGTH_LONG).show();
   }
   updateRadioUi();
  });
 }
 void startNowLoop(){
  if(nowLoop)return;nowLoop=true;
  Handler h=new Handler(Looper.getMainLooper());
  Runnable r=new Runnable(){public void run(){
   // v6.8: refresh now-playing every 25s so ♪ stays in sync
   if(radioPanel!=null&&!stations.isEmpty())fetchNowPlaying(stations.get(stationIdx));
   h.postDelayed(this,25000);
  }};
  h.postDelayed(r,25000);
 }
 String stationInitials(String name){
  StringBuilder sb=new StringBuilder();
  for(String w:name.trim().split("\\s+")){
   if(w.isEmpty()||sb.length()>=2)continue;
   char c=w.charAt(0);
   if(Character.isLetterOrDigit(c))sb.append(Character.toUpperCase(c));
  }
  return sb.length()==0?"📻":sb.toString();
 }
 // v7.8 blink: title colour alternates WHITE <-> BLACK (user
 // 16/12), smooth ~1s each way. v7.9: a dark title-sized pill
 // (set in updateRadioUi) + light stroke/shadow keep both phases
 // distinct. Runs only while a title is shown
 // AND radio is playing; stops and resets to white when the
 // title empties, station changes (title cleared) or radio stops.
 android.animation.ValueAnimator radioPulseAnim=null;
 void updateRadioNowPulse(){
  if(radioNow==null)return;
  if(Looper.myLooper()!=Looper.getMainLooper()){radioNow.post(()->updateRadioNowPulse());return;}
  boolean want=radioPlaying&&!radioNowTitle.isEmpty();
  if(want&&radioPulseRun==null){
   radioPulseDim=false;radioNow.setAlpha(1f);radioNow.setTextColor(Color.WHITE);
   radioPulseRun=new Runnable(){public void run(){
    if(radioNow==null||!radioPlaying||radioNowTitle.isEmpty()){radioPulseRun=null;return;}
    radioPulseDim=!radioPulseDim;
    if(radioPulseAnim!=null)radioPulseAnim.cancel();
    radioPulseAnim=android.animation.ValueAnimator.ofArgb(
     radioPulseDim?Color.WHITE:Color.BLACK,radioPulseDim?Color.BLACK:Color.WHITE);
    radioPulseAnim.setDuration(950);
    radioPulseAnim.setInterpolator(new DecelerateInterpolator());
    radioPulseAnim.addUpdateListener(a->{
     if(radioNow!=null)radioNow.setTextColor((Integer)a.getAnimatedValue());});
    radioPulseAnim.start();
    radioPulseHandler.postDelayed(this,1050);
   }};
   radioPulseHandler.postDelayed(radioPulseRun,350);
  }else if(!want&&radioPulseRun!=null){
   radioPulseHandler.removeCallbacks(radioPulseRun);radioPulseRun=null;
   if(radioPulseAnim!=null){radioPulseAnim.cancel();radioPulseAnim=null;}
   radioNow.animate().cancel();radioNow.setAlpha(1f);radioNow.setTextColor(Color.WHITE);
  }
 }
 void updateRadioUi(){
  updatePinnedPlayer(); // v7.28
  if(radioPanel==null||stations.isEmpty())return;
  String[] st=stations.get(stationIdx);
  boolean fav=radioFavs().contains(st[0]);
  if(radioName!=null){String rn=(radioPlaying?"🔴 ":"")+(fav?"❤️ ":"")+st[0]+"  ("+(stationIdx+1)+"/"+stations.size()+")";
   radioName.setTextSize(rn.length()>34?13f:16f);radioName.setText(rn);}
  if(radioNow!=null){radioNow.setSelected(false);
   radioNow.setText(radioNowTitle.isEmpty()?""
   :(radioNowTitle.startsWith("🔴")?radioNowTitle:"♪ "+radioNowTitle));
   // v7.9 dark pill behind title, sized to the title itself;
   // light stroke + text shadow keep black phase distinct
   if(radioNowTitle.isEmpty())radioNow.setBackground(null);
   else{GradientDrawable tp=grad(new int[]{Color.argb(225,8,14,28),Color.argb(210,16,28,52)},dp(12));
    tp.setStroke(Math.max(1,dp(1)),Color.argb(190,190,220,255));
    radioNow.setBackground(tp);}}
  updateRadioNowPulse();
  if(radioDiagView!=null){
   // hide the "παίζει" confirmation once a song title is shown
   String dg=radioDiag;
   if(!radioNowTitle.isEmpty()&&dg.contains("παίζει"))dg="";
   radioDiagView.setText(dg);
   radioDiagView.setVisibility(dg.isEmpty()?View.GONE:View.VISIBLE);
  }
  if(radioPlayBtn!=null)radioPlayBtn.setText(radioPlaying?"⏹":"▶");
  if(radioFavBtn!=null)radioFavBtn.setText(fav?"❤️":"♡");
  if(radioSleepBtn!=null)radioSleepBtn.setText(sleepLabel());
  if(radioInitials!=null)radioInitials.setText(stationInitials(st[0]));
  if(radioLogo!=null){
   radioLogo.setImageBitmap(null);radioLogo.setImageDrawable(null);
   String logo=st[2];
   if(logo==null||logo.isEmpty()||logo.toLowerCase(Locale.ROOT).endsWith(".ico")){
    // fall back to the station homepage favicon
    try{
     String host=new URL(st.length>3?st[3]:"").getHost();
     if(host!=null&&!host.isEmpty())
      logo="https://www.google.com/s2/favicons?domain="+host+"&sz=128";
    }catch(Exception e){logo="";}
   }
   if(logo!=null&&!logo.isEmpty())loadRadioLogo(logo,st[0]);
  }
 }
 void loadRadioLogo(final String url,final String stationName){
  new Thread(()->{try{
   HttpURLConnection c=(HttpURLConnection)new URL(url).openConnection();
   c.setConnectTimeout(8000);c.setReadTimeout(8000);
   c.setRequestProperty("User-Agent","Mozilla/5.0");
   final Bitmap bmp=BitmapFactory.decodeStream(c.getInputStream());
   if(bmp!=null)runOnUiThread(()->{
    // only if still on that station (no stale logo)
    if(radioLogo!=null&&!stations.isEmpty()&&stations.get(stationIdx)[0].equals(stationName))
     radioLogo.setImageBitmap(bmp);});
  }catch(Exception e){}}).start();
 }
 void stepStation(int dir){
  if(stations.isEmpty()){loadStations();return;}
  stationIdx=(stationIdx+dir+stations.size())%stations.size();
  radioNowTitle="";radioDiag="";
  sp.edit().putString("radioLast",stations.get(stationIdx)[0]).apply();
  updateRadioUi();
  if(radioPlaying)playRadio();else fetchNowPlaying(stations.get(stationIdx));
 }
 void toggleRadio(){if(radioPlaying)stopRadio();else playRadio();}
 // ICY StreamTitle: what the station plays now (when it sends it).
 void fetchNowPlaying(final String[] st){
  // v7.6: while playing, the title comes from the SAME stream
  // connection via the local ICY proxy - never a second station
  // connection (live24 single-connection). This fetch is only
  // for when NOT playing (preview), plus Kick live title.
  if(st[1].startsWith("kick:")){fetchKickTitle(st);return;}
  if(radioPlaying)return;
  final int gen=++radioGen;
  new Thread(()->{
   HttpURLConnection c=null;
   try{
    c=(HttpURLConnection)new URL(st[1]).openConnection();
    c.setConnectTimeout(7000);c.setReadTimeout(9000);
    c.setRequestProperty("Icy-MetaData","1");
    c.setRequestProperty("User-Agent","Mozilla/5.0");
    int metaint=0;
    try{metaint=Integer.parseInt(c.getHeaderField("icy-metaint"));}catch(Exception e){}
    if(metaint<=0)return;
    InputStream in=c.getInputStream();
    byte[] buf=new byte[8192];
    for(int round=0;round<3;round++){
     int left=metaint;
     while(left>0){int n=in.read(buf,0,Math.min(buf.length,left));if(n<0)return;left-=n;}
     int len=in.read();if(len<0)return;len*=16;
     if(len==0)continue;
     byte[] meta=new byte[len];int got=0;
     while(got<len){int n=in.read(meta,got,len-got);if(n<0)return;got+=n;}
     String m=new String(meta,"UTF-8");
     int a=m.indexOf("StreamTitle='");
     if(a>=0){
      int b=m.indexOf("';",a+13);
      if(b>a){
       final String title=cleanStreamTitle(m.substring(a+13,b));
       if(!title.isEmpty()){
        runOnUiThread(()->{if(gen==radioGen&&!stations.isEmpty()&&stations.get(stationIdx)[0].equals(st[0])){radioNowTitle=title;updateRadioUi();}});
        return;
       }
      }
     }
    }
   }catch(Exception e){}finally{if(c!=null)try{c.disconnect();}catch(Exception e){}}
  }).start();
 }

 void fetchKickTitle(final String[] st){
  new Thread(()->{
   try{
    String j=fetch("https://kick.com/api/v2/channels/"+st[1].substring(5));
    JSONObject o=new JSONObject(j);
    JSONObject ls=o.optJSONObject("livestream");
    if(ls!=null&&ls.optBoolean("is_live",false)){
     String t=ls.optString("session_title","").trim();
     if(!t.isEmpty())setNowTitle("🔴 "+t,st[0]);
    }
   }catch(Exception e){}
  }).start();
 }
 // v7.6 Iraklio Web Radio via Kick: API -> IVS master manifest ->
 // audio-only variant -> MediaPlayer HLS, audio only in-app.
 void playKickRadio(final String[] st,final int playGen){
  setRadioDiag("Iraklio: σύνδεση…");
  new Thread(()->{
   try{
    String j=fetch("https://kick.com/api/v2/channels/"+st[1].substring(5));
    JSONObject o=new JSONObject(j);
    String master=o.optString("playback_url","");
    JSONObject ls=o.optJSONObject("livestream");
    if(master.isEmpty()||ls==null||!ls.optBoolean("is_live",false))
     throw new Exception("not live");
    String t=ls.optString("session_title","").trim();
    if(!t.isEmpty())setNowTitle("🔴 "+t,st[0]);
    String playUrl=master;
    try{
     String mf=fetch(master);
     String[] lines=mf.split("\\r?\\n");
     String best=null;long bestBw=Long.MAX_VALUE;
     for(int i=0;i<lines.length-1;i++){
      if(!lines[i].startsWith("#EXT-X-STREAM-INF"))continue;
      String u=lines[i+1].trim();
      if(!u.startsWith("http"))continue;
      if(lines[i].contains("audio_only")){best=u;break;}
      java.util.regex.Matcher mm=java.util.regex.Pattern
       .compile("BANDWIDTH=(\\d+)").matcher(lines[i]);
      long bw=mm.find()?Long.parseLong(mm.group(1)):0;
      if(bw>0&&bw<bestBw){bestBw=bw;best=u;}
     }
     if(best!=null)playUrl=best;
    }catch(Exception e){}
    if(!radioPlaying||playGen!=radioPlayGen)return;
    setRadioDiag("Iraklio: φόρτωση ήχου…");
    android.media.MediaPlayer mp=new android.media.MediaPlayer();
    mp.setAudioStreamType(android.media.AudioManager.STREAM_MUSIC);
    mp.setDataSource(playUrl);
    mp.setOnErrorListener((m,w,e)->{runOnUiThread(()->{
     if(radioPlaying&&playGen==radioPlayGen)radioFailed(st);});return true;});
    mp.prepare();mp.start();radioFailStreak=0;
    synchronized(this){
     if(radioPlaying&&playGen==radioPlayGen)radioPlayer=mp;
     else{try{mp.stop();}catch(Exception e){}try{mp.release();}catch(Exception e){}}
    }
    setRadioDiag("🔴 Iraklio Web Radio ζωντανά");
   }catch(Exception e){
    runOnUiThread(()->{if(radioPlaying&&playGen==radioPlayGen)radioFailed(st);});
   }
  }).start();
 }
 // v7.68 (user 24/12): one sound at a time. Radio/Spaces/
 // podcast hold audio focus while playing; if another app
 // starts sound (focus LOSS/TRANSIENT) ours stops by itself.
 // CAN_DUCK (short notification) keeps playing. Opening an
 // app from here already stops ours (launchPkg/openLibraryItem/
 // openUrl/TV guide); silent screens (Settings, picker) do not.
 android.media.AudioManager audioMgr=null;
 android.media.AudioFocusRequest focusReq=null;
 android.media.AudioManager.OnAudioFocusChangeListener focusListener=null;
 void requestAudioFocus(){
  try{
   if(audioMgr==null)audioMgr=(android.media.AudioManager)getSystemService(AUDIO_SERVICE);
   if(focusListener==null)focusListener=change->{
    if(change==android.media.AudioManager.AUDIOFOCUS_LOSS
      ||change==android.media.AudioManager.AUDIOFOCUS_LOSS_TRANSIENT)
     runOnUiThread(()->{if(radioPlaying)stopRadio();if(mmPlaying)mmStop();});};
   if(Build.VERSION.SDK_INT>=26){
    if(focusReq==null)focusReq=new android.media.AudioFocusRequest.Builder(
      android.media.AudioManager.AUDIOFOCUS_GAIN)
     .setAudioAttributes(new android.media.AudioAttributes.Builder()
      .setUsage(android.media.AudioAttributes.USAGE_MEDIA)
      .setContentType(android.media.AudioAttributes.CONTENT_TYPE_MUSIC).build())
     .setOnAudioFocusChangeListener(focusListener).build();
    audioMgr.requestAudioFocus(focusReq);
   }else audioMgr.requestAudioFocus(focusListener,
    android.media.AudioManager.STREAM_MUSIC,
    android.media.AudioManager.AUDIOFOCUS_GAIN);
  }catch(Exception e){}
 }
 void releaseAudioFocusIfIdle(){
  if(radioPlaying||mmPlaying)return;
  try{
   if(audioMgr==null)return;
   if(Build.VERSION.SDK_INT>=26&&focusReq!=null)audioMgr.abandonAudioFocusRequest(focusReq);
   else audioMgr.abandonAudioFocus(focusListener);
  }catch(Exception e){}
 }
 void playRadio(){
  if(stations.isEmpty()){loadStations();Toast.makeText(this,"Φόρτωση σταθμών…",Toast.LENGTH_SHORT).show();return;}
  if(mmPlaying)mmStop();
  stopRadioPlayerOnly();
  final String[] st=stations.get(stationIdx);
  sp.edit().putString("radioLast",st[0]).apply();
  radioPlaying=true;final int playGen=++radioPlayGen;requestAudioFocus();updateRadioUi();
  Toast.makeText(this,"📻 "+st[0],Toast.LENGTH_SHORT).show();
  // v7.3: Sfera 102.2 is a raw AAC (ADTS) stream and the Mi Box
  // MediaPlayer would not play it on the device (stream verified
  // live, no MP3 version exists) - decode it ourselves.
  if(st[0].equals("Sfera 102.2")){playAacRadio(st,playGen);return;}
  if(st[1].startsWith("kick:")){playKickRadio(st,playGen);return;}
  // v7.6 play through the local ICY proxy so the song title is
  // read from the same connection; fall back to direct once.
  final String proxyUrl=startRadioProxy(st,playGen);
  new Thread(()->{
   String[] tries=proxyUrl!=null?new String[]{proxyUrl,st[1]}:new String[]{st[1]};
   for(int ti=0;ti<tries.length;ti++){
    try{
     android.media.MediaPlayer mp=new android.media.MediaPlayer();
     mp.setAudioStreamType(android.media.AudioManager.STREAM_MUSIC);
     mp.setDataSource(tries[ti]);
     final boolean viaProxy=ti==0&&proxyUrl!=null;
     mp.setOnErrorListener((m,w,e)->{runOnUiThread(()->{
      if(radioPlaying&&playGen==radioPlayGen)radioFailed(st);});return true;});
     mp.prepare();mp.start();radioFailStreak=0;
     synchronized(this){if(radioPlaying&&playGen==radioPlayGen)radioPlayer=mp;
      else{try{mp.stop();}catch(Exception e){}try{mp.release();}catch(Exception e){}}}
     if(!viaProxy)fetchNowPlaying(st);
     return;
    }catch(Exception e){
     if(!radioPlaying||playGen!=radioPlayGen)return;
     if(ti==tries.length-1)
      runOnUiThread(()->{if(radioPlaying&&playGen==radioPlayGen)radioFailed(st);});
    }
   }
  }).start();
 }
 void stopRadioPlayerOnly(){
  aacStop=true;stopRadioProxy();
  try{if(aacConn!=null)aacConn.disconnect();}catch(Exception e){}
  aacConn=null;
  try{if(aacTrack!=null){aacTrack.pause();aacTrack.flush();aacTrack.stop();aacTrack.release();}}catch(Exception e){}
  aacTrack=null;
  synchronized(this){
   if(radioPlayer!=null){try{radioPlayer.stop();}catch(Exception e){}
    try{radioPlayer.release();}catch(Exception e){}radioPlayer=null;}
  }
 }
 // v7.5 Sfera AAC v3. Stream verified live 16/12: AAC-LC
 // 44.1kHz stereo 128k, ADTS, icy-metaint only when requested
 // (we send Icy-MetaData: 0), MP3 alternative in radio-browser
 // (securestreams3.autopo.st) is dead. v7.3/v7.4 manual raw-AAC
 // decode stayed silent on the Mi Box with no error shown, so
 // now three strategies in order, each with a 7s no-audio
 // watchdog (previously a silent codec looped forever):
 //  1) MediaExtractor (system ADTS parser) + MediaCodec
 //  2) manual ADTS frames WITH header, is-adts, software decoder
 //  3) manual raw AAC frames, software decoder
 // Plain diagnostics are shown in the radio UI (radioDiag).
 void setRadioDiag(final String msg){
  radioDiag=msg;runOnUiThread(()->updateRadioUi());
 }
 android.media.AudioTrack makeRadioTrack(int rate,int chan){
  int chCfg=chan==1?android.media.AudioFormat.CHANNEL_OUT_MONO
   :android.media.AudioFormat.CHANNEL_OUT_STEREO;
  int minBuf=android.media.AudioTrack.getMinBufferSize(rate,chCfg,
   android.media.AudioFormat.ENCODING_PCM_16BIT);
  int bufSize=Math.max(minBuf,rate*2);
  android.media.AudioTrack track;
  if(Build.VERSION.SDK_INT>=23){
   track=new android.media.AudioTrack.Builder()
    .setAudioAttributes(new android.media.AudioAttributes.Builder()
     .setUsage(android.media.AudioAttributes.USAGE_MEDIA)
     .setContentType(android.media.AudioAttributes.CONTENT_TYPE_MUSIC).build())
    .setAudioFormat(new android.media.AudioFormat.Builder()
     .setEncoding(android.media.AudioFormat.ENCODING_PCM_16BIT)
     .setSampleRate(rate).setChannelMask(chCfg).build())
    .setBufferSizeInBytes(bufSize)
    .setTransferMode(android.media.AudioTrack.MODE_STREAM).build();
  }else{
   track=new android.media.AudioTrack(android.media.AudioManager.STREAM_MUSIC,
    rate,chCfg,android.media.AudioFormat.ENCODING_PCM_16BIT,
    bufSize,android.media.AudioTrack.MODE_STREAM);
  }
  aacTrack=track;track.setVolume(1.0f);track.play();
  return track;
 }
 long drainAac(android.media.MediaCodec codec,android.media.AudioTrack track,int playGen){
  long written=0;
  android.media.MediaCodec.BufferInfo info=new android.media.MediaCodec.BufferInfo();
  while(true){
   int outIdx=codec.dequeueOutputBuffer(info,10000);
   if(outIdx==android.media.MediaCodec.INFO_TRY_AGAIN_LATER)break;
   if(outIdx==android.media.MediaCodec.INFO_OUTPUT_FORMAT_CHANGED)continue;
   if(outIdx<0)continue;
   if(info.size>0&&track!=null&&!aacStop&&playGen==radioPlayGen){
    java.nio.ByteBuffer ob=codec.getOutputBuffer(outIdx);
    ob.position(info.offset);ob.limit(info.offset+info.size);
    byte[] pcm=new byte[info.size];ob.get(pcm);
    int off=0;
    while(off<pcm.length&&!aacStop&&playGen==radioPlayGen){
     int w=track.write(pcm,off,pcm.length-off);
     if(w<=0)break;off+=w;written+=w;
    }
   }
   codec.releaseOutputBuffer(outIdx,false);
  }
  return written;
 }
 // returns PCM bytes written; throws/returns 0 when no audio
 long aacViaExtractor(String url,int playGen)throws Exception{
  android.media.MediaExtractor ex=new android.media.MediaExtractor();
  android.media.MediaCodec codec=null;android.media.AudioTrack track=null;
  long pcm=0;long started=System.currentTimeMillis();
  try{
   Map<String,String> hdr=new HashMap<>();
   hdr.put("User-Agent","Mozilla/5.0");hdr.put("Icy-MetaData","0");
   ex.setDataSource(url,hdr);
   int trackIdx=-1;android.media.MediaFormat fmt=null;
   for(int i=0;i<ex.getTrackCount();i++){
    android.media.MediaFormat f=ex.getTrackFormat(i);
    String mime=f.getString(android.media.MediaFormat.KEY_MIME);
    if(mime!=null&&mime.startsWith("audio/")){trackIdx=i;fmt=f;break;}
   }
   if(trackIdx<0)throw new Exception("no audio track");
   ex.selectTrack(trackIdx);
   int rate=fmt.getInteger(android.media.MediaFormat.KEY_SAMPLE_RATE);
   int chan=fmt.getInteger(android.media.MediaFormat.KEY_CHANNEL_COUNT);
   setRadioDiag("Σφαίρα: σύνδεση OK ("+rate+"Hz), αποκωδικοποίηση…");
   codec=android.media.MediaCodec.createDecoderByType(
    fmt.getString(android.media.MediaFormat.KEY_MIME));
   codec.configure(fmt,null,null,0);codec.start();
   track=makeRadioTrack(rate,chan);
   long ptsUs=0;
   while(!aacStop&&radioPlaying&&playGen==radioPlayGen){
    if(pcm==0&&System.currentTimeMillis()-started>7000)
     throw new Exception("no audio in 7s (extractor)");
    int inIdx=codec.dequeueInputBuffer(50000);
    if(inIdx>=0){
     java.nio.ByteBuffer ib=codec.getInputBuffer(inIdx);ib.clear();
     int n=ex.readSampleData(ib,0);
     if(n<0){codec.queueInputBuffer(inIdx,0,0,ptsUs,
       android.media.MediaCodec.BUFFER_FLAG_END_OF_STREAM);break;}
     long t=ex.getSampleTime();if(t>=0)ptsUs=t;
     codec.queueInputBuffer(inIdx,0,n,ptsUs,0);
     ex.advance();
    }
    pcm+=drainAac(codec,track,playGen);
    if(pcm>0&&radioDiag.startsWith("Σφαίρα: σύνδεση"))
     setRadioDiag("♪ Σφαίρα 102.2 παίζει");
   }
   pcm+=drainAac(codec,track,playGen);
   return pcm;
  }finally{
   try{if(codec!=null){codec.stop();codec.release();}}catch(Exception e){}
   try{if(track!=null){track.pause();track.flush();track.stop();track.release();}}catch(Exception e){}
   if(aacTrack==track)aacTrack=null;
   try{ex.release();}catch(Exception e){}
  }
 }
 long aacManual(String url,int playGen,boolean withHeader)throws Exception{
  HttpURLConnection c=null;android.media.MediaCodec codec=null;
  android.media.AudioTrack track=null;long pcm=0;long ptsUs=0;
  long started=System.currentTimeMillis();
  try{
   c=(HttpURLConnection)new URL(url).openConnection();aacConn=c;
   c.setConnectTimeout(10000);c.setReadTimeout(8000);
   c.setRequestProperty("User-Agent","Mozilla/5.0");
   c.setRequestProperty("Icy-MetaData","0");
   c.setRequestProperty("Accept","audio/aac,*/*");
   if(c.getResponseCode()>=400)throw new Exception("http "+c.getResponseCode());
   InputStream in=new BufferedInputStream(c.getInputStream(),65536);
   int[] rates={96000,88200,64000,48000,44100,32000,24000,22050,16000,12000,11025,8000,7350};
   byte[] hdr=new byte[9];
   while(!aacStop&&radioPlaying&&playGen==radioPlayGen){
    if(pcm==0&&System.currentTimeMillis()-started>7000)
     throw new Exception("no audio in 7s (manual"+(withHeader?" adts":" raw")+")");
    int b0=in.read();if(b0<0)break;
    if(b0!=0xFF)continue;
    int b1=in.read();if(b1<0)break;
    if((b1&0xF6)!=0xF0)continue;
    hdr[0]=(byte)b0;hdr[1]=(byte)b1;
    int got=0;while(got<5){int n=in.read(hdr,2+got,5-got);if(n<0)break;got+=n;}
    if(got<5)break;
    int profile=((hdr[2]>>6)&3)+1;
    int sIdx=(hdr[2]>>2)&15;
    int chan=((hdr[2]&1)<<2)|((hdr[3]>>6)&3);
    int frameLen=((hdr[3]&3)<<11)|((hdr[4]&0xFF)<<3)|((hdr[5]>>5)&7);
    boolean crc=(hdr[1]&1)==0;
    int headLen=crc?9:7;
    if(sIdx>=rates.length||chan==0||chan>6||frameLen<=headLen||frameLen>8192)continue;
    if(crc){int g2=0;while(g2<2){int n=in.read(hdr,7+g2,2-g2);if(n<0)break;g2+=n;}if(g2<2)break;}
    byte[] payload=new byte[frameLen-headLen];
    got=0;while(got<payload.length){int n=in.read(payload,got,payload.length-got);if(n<0)break;got+=n;}
    if(got<payload.length)break;
    byte[] frame;
    if(withHeader){
     frame=new byte[frameLen];
     System.arraycopy(hdr,0,frame,0,headLen);
     System.arraycopy(payload,0,frame,headLen,payload.length);
    }else frame=payload;
    if(codec==null){
     int rate=rates[sIdx];
     android.media.MediaFormat fmt=android.media.MediaFormat.createAudioFormat(
      android.media.MediaFormat.MIMETYPE_AUDIO_AAC,rate,chan);
     fmt.setInteger(android.media.MediaFormat.KEY_AAC_PROFILE,profile);
     fmt.setInteger(android.media.MediaFormat.KEY_MAX_INPUT_SIZE,8192);
     if(withHeader)fmt.setInteger("is-adts",1);
     else{
      int asc=((profile-1)<<11)|(sIdx<<7)|(chan<<3);
      fmt.setByteBuffer("csd-0",java.nio.ByteBuffer.wrap(new byte[]{(byte)(asc>>8),(byte)asc}));
     }
     try{codec=android.media.MediaCodec.createByCodecName("OMX.google.aac.decoder");}
     catch(Exception e){codec=android.media.MediaCodec.createDecoderByType(
      android.media.MediaFormat.MIMETYPE_AUDIO_AAC);}
     codec.configure(fmt,null,null,0);codec.start();
     track=makeRadioTrack(rate,chan);
     setRadioDiag("Σφαίρα: σύνδεση OK ("+rate+"Hz), αποκωδικοποίηση…");
    }
    boolean queued=false;
    for(int tries=0;tries<6&&!queued;tries++){
     int inIdx=codec.dequeueInputBuffer(50000);
     if(inIdx>=0){
      java.nio.ByteBuffer ib=codec.getInputBuffer(inIdx);
      ib.clear();ib.put(frame);
      codec.queueInputBuffer(inIdx,0,frame.length,ptsUs,0);
      ptsUs+=1024L*1000000L/rates[sIdx];
      queued=true;
     }else pcm+=drainAac(codec,track,playGen);
    }
    pcm+=drainAac(codec,track,playGen);
    if(pcm>0&&radioDiag.startsWith("Σφαίρα: σύνδεση"))
     setRadioDiag("♪ Σφαίρα 102.2 παίζει");
   }
   return pcm;
  }finally{
   try{if(codec!=null){codec.stop();codec.release();}}catch(Exception e){}
   try{if(track!=null){track.pause();track.flush();track.stop();track.release();}}catch(Exception e){}
   if(aacTrack==track)aacTrack=null;
   try{if(c!=null)c.disconnect();}catch(Exception e){}
   if(aacConn==c)aacConn=null;
  }
 }
 void playAacRadio(final String[] st,final int playGen){
  aacStop=false;
  setRadioDiag("Σφαίρα: σύνδεση…");
  // v7.6: decode from the local ICY proxy (same single upstream
  // connection, metadata stripped + song title parsed). Direct
  // manual decode remains as last resort so the confirmed v7.5
  // playback path is never lost.
  final String proxyUrl=startRadioProxy(st,playGen);
  new Thread(()->{
   String https=st[1],http=st[1].replace("https://","http://");
   String src=proxyUrl!=null?proxyUrl:https;
   String[] names={"τρόπος 1 (σύστημα)","τρόπος 2 (ADTS)","τρόπος 3 (raw)","τρόπος 4 (απευθείας)"};
   long pcm=0;String lastErr="";
   for(int attempt=0;attempt<4;attempt++){
    if(aacStop||!radioPlaying||playGen!=radioPlayGen)return;
    try{
     if(attempt==0)pcm=aacViaExtractor(src,playGen);
     else if(attempt==1)pcm=aacManual(src,playGen,true);
     else if(attempt==2)pcm=aacManual(proxyUrl!=null?src:http,playGen,false);
     else pcm=aacManual(https,playGen,true);
    }catch(Exception e){
     lastErr=e.getMessage()==null?e.toString():e.getMessage();
     pcm=0;
    }
    if(aacStop||!radioPlaying||playGen!=radioPlayGen)return;
    if(pcm>0)break;
    if(attempt<3)setRadioDiag("Σφαίρα: "+names[attempt]+" δεν έδωσε ήχο, δοκιμή "+names[attempt+1]+"…");
   }
   if(aacStop||!radioPlaying||playGen!=radioPlayGen)return;
   if(pcm>0){
    // played, then the stream ended
    setRadioDiag("Σφαίρα: η ροή σταμάτησε");
   }else{
    setRadioDiag("Σφαίρα δεν έδωσε ήχο ("+lastErr+")");
   }
   runOnUiThread(()->{if(radioPlaying&&playGen==radioPlayGen)radioFailed(st);});
  }).start();
 }
 void radioFailed(String[] st){
  // v6.8: dead station -> drop it from the list, auto-try next (max 3)
  // v7.2: pinned Sfera 102.2 + 80s are never dropped (stream verified
  // live 16/12: 200 audio/aac 128k, icy-name Sfera 102.2); a transient
  // failure retries the same station once instead of deleting it.
  stopRadioPlayerOnly();
  boolean pinned=isPinnedStation(st);
  if(pinned&&radioFailStreak==0&&radioPlaying){
   radioFailStreak++;
   Toast.makeText(this,"«"+st[0]+"» — ξανά προσπάθεια…",Toast.LENGTH_SHORT).show();
   playRadio();return;
  }
  int idx=-1;
  for(int i=0;i<stations.size();i++)if(stations.get(i)[0].equals(st[0])){idx=i;break;}
  // v7.6 favourites are never dropped either (kept, marked ⚠)
  boolean isFav=radioFavs().contains(st[0]);
  if(!pinned&&!isFav&&idx>=0&&stations.size()>1)stations.remove(idx);
  else if(isFav&&idx>=0&&stations.get(idx).length>6)stations.get(idx)[6]="1";
  if((pinned||isFav)&&idx>=0&&stations.size()>1)stationIdx=(idx+1)%stations.size();
  if(stationIdx>=stations.size())stationIdx=0;
  radioNowTitle="";
  radioFailStreak++;
  if(radioPlaying&&radioFailStreak<=3&&!stations.isEmpty()){
   Toast.makeText(this,"«"+st[0]+"» δεν παίζει — επόμενος: "+stations.get(stationIdx)[0],Toast.LENGTH_LONG).show();
   updateRadioUi();playRadio();
  }else{
   radioPlaying=false;radioFailStreak=0;updateRadioUi();
   Toast.makeText(this,"Ο σταθμός δεν απάντησε — δοκιμάστε επόμενο ▶|",Toast.LENGTH_LONG).show();
  }
 }
 void stopRadio(){radioPlaying=false;radioPlayGen++;stopRadioPlayerOnly();
  if(sleepRun!=null&&sleepUntilMs>0&&System.currentTimeMillis()<sleepUntilMs){
   // manual stop cancels a pending sleep timer
   sleepHandler.removeCallbacks(sleepRun);sleepRun=null;sleepUntilMs=0;}
  updateRadioUi();releaseAudioFocusIfIdle();}

 // ===== v7.11 MULTIMEDIA: Ελληνικά Spaces + Ελληνικά Podcast =====
 // Optional widget-bar cards, NEITHER default (user 16/12: «Να
 // μην είναι default», add via Προσθήκη). Spaces logic reused
 // from X Greek Spaces app: fetchaspace recent scan -> status
 // batch -> AudioSpaceById guest details -> live_video_stream
 // HLS, anonymous, no X account. Podcast: iTunes Search API
 // (no key/account) + public RSS feeds. Mutual exclusion with
 // radio; auto-stop on app open / leaving home (onPause).
 android.media.MediaPlayer mmPlayer=null; boolean mmPlaying=false,mmPaused=false;
 String mmKind="",mmTitle="",mmUrl="",mmArt=""; int mmGen=0;
 String mmSpaceTopic="",mmSpaceListeners=""; // v7.15 now-playing line
 volatile android.media.AudioTrack mmTrack=null;
 WebView mmWeb=null; boolean mmWebReady=false; String mmPendingSpaceUrl=null;
 volatile String mmDiag="";
 TextView podTileRemain=null; Button podTilePause=null;
 Runnable mmInfoRefresh=null; android.widget.ProgressBar mmProgress=null;
 List<String[]> mmSpaces=new ArrayList<>(),mmPods=new ArrayList<>(),mmEps=new ArrayList<>();
 String mmScanned="",mmPodFeed="",mmPodName="",mmPodArt="";
 TextView mmInfoView=null; Runnable mmUiRefresh=null;
 // v7.28 (user 17/12): Spaces auto-refresh every 2.5 min while
 // the Spaces panel is open, and on the home Spaces card.
 // Background only: the hidden WebView+hls.js audio, Sfera AAC
 // and podcast paths are never touched; a refresh that comes
 // back empty keeps the previous list; the playing Space row
 // is kept even if the scan drops it; selection follows host.
 static final long MM_SPACES_REFRESH_MS=150000;
 boolean mmSpacesPanelOpen=false,mmSpacesBusy=false;
 long mmSpacesLastLoadAt=0; String mmSpacesQuery="";
 Handler mmSpacesHandler=new Handler(Looper.getMainLooper());
 Runnable mmSpacesAutoRun=null; TextView mmUpdatedView=null;
 int mmPanelRowCur=0,mmPanelRestoreRow=-1;
 void mmSpacesStamp(){
  mmSpacesLastLoadAt=System.currentTimeMillis();
  if(mmUpdatedView!=null){
   String t=new SimpleDateFormat("HH:mm",Locale.ROOT).format(new Date());
   mmUpdatedView.setText("↻ ενημερώθηκε "+t+" · αυτόματη ανανέωση κάθε 2,5′");
   mmUpdatedView.setVisibility(View.VISIBLE);
  }
 }
 // after a background refresh: keep playing row, restore selection
 void mmSpacesAfterAuto(List<String[]> old,String selHost){
  if(mmPlaying&&mmKind.equals("space")){
   boolean found=false;
   for(String[] sp2:mmSpaces)if(mmTitle.equals("@"+sp2[1]))found=true;
   if(!found)for(String[] sp2:old)
    if(mmTitle.equals("@"+sp2[1])){mmSpaces.add(0,sp2);break;}
  }
  if(selHost!=null&&!selHost.isEmpty())
   for(int i=0;i<mmSpaces.size();i++)
    if(mmSpaces.get(i)[1].equalsIgnoreCase(selHost)){mmPanelRestoreRow=i;break;}
  mmSpacesStamp();
  if(wSpaces!=null)wSpaces.setText(bcColored(spacesWidgetBody()));
  if(mmUiRefresh!=null)mmUiRefresh.run();
  updatePinnedPlayer();
 }
 void mmSpacesAutoRefresh(){
  if(mmSpacesBusy)return;
  mmSpacesBusy=true;
  final List<String[]> old=new ArrayList<>(mmSpaces);
  String sel="";
  if(mmSpacesPanelOpen&&mmPanelRowCur>=0&&mmPanelRowCur<old.size())
   sel=old.get(mmPanelRowCur)[1];
  final String selHost=sel;
  Runnable done=()->{
   mmSpacesBusy=false;
   if(mmSpaces.isEmpty()&&!old.isEmpty())mmSpaces=old; // keep previous on empty/failed
   mmSpacesAfterAuto(old,selHost);
  };
  if(mmSpacesPanelOpen&&!mmSpacesQuery.isEmpty())
   mmSearchSpaces(mmSpacesQuery,done);
  else mmLoadSpaces(done);
 }
 void startSpacesAutoRefresh(){
  stopSpacesAutoRefresh();
  mmSpacesAutoRun=new Runnable(){public void run(){
   if(!mmSpacesPanelOpen)return;
   mmSpacesAutoRefresh();
   mmSpacesHandler.postDelayed(this,MM_SPACES_REFRESH_MS);
  }};
  mmSpacesHandler.postDelayed(mmSpacesAutoRun,MM_SPACES_REFRESH_MS);
 }
 void stopSpacesAutoRefresh(){
  if(mmSpacesAutoRun!=null){mmSpacesHandler.removeCallbacks(mmSpacesAutoRun);mmSpacesAutoRun=null;}
 }
 android.animation.ObjectAnimator mmPulse=null;
 Handler mmHandler=new Handler(Looper.getMainLooper()); Runnable mmTick=null;
 Map<String,Bitmap> mmImgCache=new HashMap<>();
 String mmGuestTok=""; long mmGuestAt=0;
 static final String MM_BEARER="AAAAAAAAAAAAAAAAAAAAANRILgAAAAAAnNwIzUejRCOuH5E6I8xnZz4puTs%3D1Zv7ttfk8LF81IUq16cHjhLTvJu4FA33AGWWjCpTnA";
 String mmHttp(String url,String method,String body,Map<String,String> headers){
  try{
   HttpURLConnection c=(HttpURLConnection)new URL(url).openConnection();
   c.setConnectTimeout(12000);c.setReadTimeout(20000);
   c.setRequestProperty("User-Agent","Mozilla/5.0 (Linux; Android TV) GreekTVLauncher/7.15");
   if(headers!=null)for(Map.Entry<String,String> e:headers.entrySet())
    c.setRequestProperty(e.getKey(),e.getValue());
   if(method!=null&&method.equals("POST")){
    c.setRequestMethod("POST");c.setDoOutput(true);
    byte[] b=(body==null?"":body).getBytes("UTF-8");
    c.setRequestProperty("Content-Length",String.valueOf(b.length));
    OutputStream os=c.getOutputStream();os.write(b);os.close();
   }
   int code=c.getResponseCode();
   InputStream in=code>=200&&code<300?c.getInputStream():c.getErrorStream();
   if(in==null)return "";
   BufferedReader br=new BufferedReader(new InputStreamReader(in,"UTF-8"));
   StringBuilder sb=new StringBuilder();String l;
   while((l=br.readLine())!=null&&sb.length()<4000000)sb.append(l).append('\n');
   br.close();return code>=200&&code<300?sb.toString():"";
  }catch(Exception e){return "";}
 }
 Map<String,String> mmHdr(String... kv){
  Map<String,String> m=new HashMap<>();
  for(int i=0;i+1<kv.length;i+=2)m.put(kv[i],kv[i+1]);return m;
 }
 String mmGuest(){
  if(!mmGuestTok.isEmpty()&&System.currentTimeMillis()-mmGuestAt<80*60*1000)return mmGuestTok;
  String r=mmHttp("https://api.twitter.com/1.1/guest/activate.json","POST","",
   mmHdr("Authorization","Bearer "+MM_BEARER));
  try{mmGuestTok=new JSONObject(r).optString("guest_token","");
   mmGuestAt=System.currentTimeMillis();}catch(Exception e){}
  return mmGuestTok;
 }
 Map<String,String> mmXHdr(){
  return mmHdr("Authorization","Bearer "+MM_BEARER,"x-guest-token",mmGuest(),
   "x-twitter-active-user","yes","x-twitter-client-language","el");
 }
 String[] mmSpaceDetails(String id){
  try{
   JSONObject vars=new JSONObject();vars.put("id",id);vars.put("isMetatagsQuery",false);
   vars.put("withReplays",false);vars.put("withListeners",true);
   String feats="{\"spaces_2022_h2_clipping\":true,\"responsive_web_graphql_exclude_directive_enabled\":true,\"creator_subscriptions_tweet_preview_api_enabled\":true,\"rweb_tipjar_consumption_enabled\":true,\"verified_phone_label_enabled\":false,\"communities_web_enable_tweet_community_results_fetch\":true,\"c9s_tweet_anatomy_moderator_badge_enabled\":true,\"articles_preview_enabled\":true,\"responsive_web_graphql_skip_user_profile_image_extensions_enabled\":false,\"tweetypie_unmention_optimization_enabled\":true,\"responsive_web_edit_tweet_api_enabled\":true,\"graphql_is_translatable_rweb_tweet_is_translatable_enabled\":true,\"view_counts_everywhere_api_enabled\":true,\"longform_notetweets_consumption_enabled\":true,\"responsive_web_twitter_article_tweet_consumption_enabled\":true,\"tweet_awards_web_tipping_enabled\":false,\"creator_subscriptions_quote_tweet_preview_enabled\":false,\"freedom_of_speech_not_reach_fetch_enabled\":true,\"standardized_nudges_misinfo\":true,\"tweet_with_visibility_results_prefer_gql_limited_actions_policy_enabled\":true,\"rweb_video_timestamps_enabled\":true,\"longform_notetweets_rich_text_read_enabled\":true,\"longform_notetweets_inline_media_enabled\":true,\"responsive_web_graphql_timeline_navigation_enabled\":true,\"responsive_web_enhance_cards_enabled\":false}";
   String url="https://twitter.com/i/api/graphql/d03OdorPdZ_sH9V3D1_yWQ/AudioSpaceById?variables="
    +URLEncoder.encode(vars.toString(),"UTF-8")+"&features="+URLEncoder.encode(feats,"UTF-8");
   JSONObject d=new JSONObject(mmHttp(url,"GET","",mmXHdr()));
   JSONObject a=d.optJSONObject("data");if(a==null)return null;
   a=a.optJSONObject("audioSpace");if(a==null)return null;
   JSONObject m=a.optJSONObject("metadata");if(m==null)return null;
   if(!"Running".equals(m.optString("state","")))return null;
   JSONObject p=a.optJSONObject("participants");
   int listeners=p==null?0:p.optInt("total",0);
   if(listeners<=0)return null;
   JSONObject creator=new JSONObject();
   JSONObject cr=m.optJSONObject("creator_results");
   if(cr!=null){JSONObject res=cr.optJSONObject("result");
    if(res!=null&&res.optJSONObject("legacy")!=null)creator=res.optJSONObject("legacy");}
   String user=creator.optString("screen_name","");
   String name=creator.optString("name","");
   String avatar=creator.optString("profile_image_url_https","");
   if(user.isEmpty()&&p!=null){
    JSONArray admins=p.optJSONArray("admins");
    if(admins!=null&&admins.length()>0){JSONObject ad=admins.optJSONObject(0);
     if(ad!=null){user=ad.optString("twitter_screen_name","");
      name=ad.optString("display_name","");avatar=ad.optString("avatar_url","");}}}
   return new String[]{m.optString("rest_id",id),user,name,avatar,
    String.valueOf(listeners),m.optString("title",""),m.optString("media_key","")};
  }catch(Exception e){return null;}
 }
 void mmLoadSpaces(Runnable done){
  new Thread(()->{
   List<String[]> out=new ArrayList<>();String scanned="";
   try{
    JSONObject d=new JSONObject(mmHttp(
     "https://fetchaspace.xspaces.workers.dev/api/recent?liveCandidates=compact","GET","",null));
    List<String> ids=new ArrayList<>();
    for(String key:new String[]{"results","liveCandidates"}){
     JSONArray arr=d.optJSONArray(key);if(arr==null)continue;
     for(int i=0;i<arr.length();i++){JSONObject o=arr.optJSONObject(i);
      if(o==null)continue;String id=o.optString("space_id","");
      if(!id.isEmpty()&&!ids.contains(id))ids.add(id);}
    }
    scanned="Σαρώθηκαν "+ids.size()+" ελληνικά Spaces";
    List<String> liveIds=new ArrayList<>();
    for(int i=0;i<ids.size();i+=20){
     JSONObject body=new JSONObject();JSONArray ja=new JSONArray();
     for(int j=i;j<Math.min(ids.size(),i+20);j++)ja.put(ids.get(j));
     body.put("ids",ja);body.put("details",true);
     JSONObject s=new JSONObject(mmHttp(
      "https://fetchaspace.xspaces.workers.dev/api/space-status","POST",body.toString(),
      mmHdr("Content-Type","application/json")));
     JSONObject st=s.optJSONObject("statuses");
     if(st!=null){Iterator<String> it=st.keys();
      while(it.hasNext()){String k=it.next();JSONObject v=st.optJSONObject(k);
       if(v!=null&&v.optBoolean("live",false)&&!liveIds.contains(k))liveIds.add(k);}}
     JSONObject sp2=s.optJSONObject("spaces");
     if(sp2!=null){Iterator<String> it=sp2.keys();
      while(it.hasNext()){String k=it.next();
       if(!liveIds.contains(k))liveIds.add(k);}}
    }
    for(String id:liveIds){String[] det=mmSpaceDetails(id);if(det!=null)out.add(det);}
    Set<String> favs=mmSpaceFavs();
    Collections.sort(out,(x,y)->{
     boolean fx=favs.contains(x[1].toLowerCase(Locale.ROOT));
     boolean fy=favs.contains(y[1].toLowerCase(Locale.ROOT));
     if(fx!=fy)return fx?-1:1;
     return Integer.parseInt(y[4])-Integer.parseInt(x[4]);});
   }catch(Exception e){}
   final List<String[]> fo=out;final String fs=scanned;
   runOnUiThread(()->{mmSpaces=fo;mmScanned=fs;mmSpacesStamp();if(done!=null)done.run();});
  }).start();
 }
 Set<String> mmSpaceFavs(){
  Set<String> s=new HashSet<>();
  try{JSONArray a=new JSONArray(sp.getString("spaceFavs","[]"));
   for(int i=0;i<a.length();i++)s.add(a.optString(i,"").toLowerCase(Locale.ROOT));
  }catch(Exception e){}
  return s;
 }
 void mmToggleSpaceFav(String user){
  if(user==null||user.isEmpty())return;
  List<String> l=new ArrayList<>(mmSpaceFavs());
  String u=user.toLowerCase(Locale.ROOT);
  if(l.contains(u)){l.remove(u);
   Toast.makeText(this,"@"+user+" αφαιρέθηκε από αγαπημένους",Toast.LENGTH_SHORT).show();}
  else{l.add(u);
   Toast.makeText(this,"❤️ @"+user+" στους αγαπημένους",Toast.LENGTH_SHORT).show();}
  sp.edit().putString("spaceFavs",new JSONArray(l).toString()).apply();
 }
 // v7.15: Spaces by @user and by #hashtag/keyword (user
 // 16/12). Same fetchaspace search + status + AudioSpaceById
 // logic as standalone X Greek Spaces app. Playback path
 // (WebView+hls.js, confirmed Mi Box v7.14) untouched.
 boolean mmFavChecking=false; long mmFavCheckAt=0;
 String mmCleanHandle(String raw){
  if(raw==null)return "";
  String u=raw.trim().replaceAll("(?i)https?://(x|twitter)\\.com/","");
  u=u.split("[/?#\\s]")[0].replace("@","");
  return u.matches("[A-Za-z0-9_]{1,30}")?u:"";
 }
 // cb receives live space row or null; found[0]=any result seen
 void mmSpaceByUser(final String user,final java.util.function.Consumer<String[]> cb){
  for(String[] sp2:mmSpaces)
   if(sp2[1].equalsIgnoreCase(user)){cb.accept(sp2);return;}
  new Thread(()->{
   String[] found=null;
   try{
    JSONObject body=new JSONObject();body.put("query","@"+user);
    JSONObject d=new JSONObject(mmHttp(
     "https://fetchaspace.xspaces.workers.dev/api/search?liveCandidates=compact",
     "POST",body.toString(),mmHdr("Content-Type","application/json")));
    JSONArray arr=d.optJSONArray("results");
    if(arr!=null)for(int i=0;i<Math.min(arr.length(),8)&&found==null;i++){
     JSONObject o=arr.optJSONObject(i);if(o==null)continue;
     String id=o.optString("space_id","");if(id.isEmpty())continue;
     String[] det=mmSpaceDetails(id);
     if(det!=null&&(det[1].equalsIgnoreCase(user)
       ||o.optString("username","").replace("@","").equalsIgnoreCase(user)))
      found=det;
    }
   }catch(Exception e){}
   final String[] ff=found;
   runOnUiThread(()->cb.accept(ff));
  }).start();
 }
 void mmSearchSpaces(final String query,final Runnable done){
  new Thread(()->{
   List<String[]> out=new ArrayList<>();
   try{
    // fetchaspace returns HTTP 400 for a leading # (verified
    // live 16/12) - send the tag/word without it
    JSONObject body=new JSONObject();
    body.put("query",query.replaceFirst("^#+","").trim());
    JSONObject d=new JSONObject(mmHttp(
     "https://fetchaspace.xspaces.workers.dev/api/search?liveCandidates=compact",
     "POST",body.toString(),mmHdr("Content-Type","application/json")));
    List<String> ids=new ArrayList<>();
    JSONArray arr=d.optJSONArray("results");
    if(arr!=null)for(int i=0;i<Math.min(arr.length(),25);i++){
     JSONObject o=arr.optJSONObject(i);if(o==null)continue;
     String id=o.optString("space_id","");
     if(!id.isEmpty()&&!ids.contains(id))ids.add(id);}
    for(String id:ids){String[] det=mmSpaceDetails(id);if(det!=null)out.add(det);}
    Set<String> favs=mmSpaceFavs();
    Collections.sort(out,(x,y)->{
     boolean fx=favs.contains(x[1].toLowerCase(Locale.ROOT));
     boolean fy=favs.contains(y[1].toLowerCase(Locale.ROOT));
     if(fx!=fy)return fx?-1:1;
     return Integer.parseInt(y[4])-Integer.parseInt(x[4]);});
   }catch(Exception e){}
   final List<String[]> fo=out;
   runOnUiThread(()->{mmSpaces=fo;
    mmScanned="Αναζήτηση «"+query+"» · "+fo.size()+" live";mmSpacesStamp();
    if(done!=null)done.run();});
  }).start();
 }
 void mmNotifyFavLive(String[] s){
  try{
   String key=s[1].toLowerCase(Locale.ROOT);
   String seen=sp.getString("spaceFavNotified","");
   if(seen.contains(key+"="+s[0]+";"))return;
   sp.edit().putString("spaceFavNotified",seen+key+"="+s[0]+";").apply();
   NotificationManager nm=(NotificationManager)getSystemService(NOTIFICATION_SERVICE);
   if(nm==null)return;
   if(Build.VERSION.SDK_INT>=26){
    NotificationChannel ch=new NotificationChannel("spacesfav",
     "Αγαπημένοι στα Spaces",NotificationManager.IMPORTANCE_DEFAULT);
    nm.createNotificationChannel(ch);}
   Intent open=new Intent(this,MainActivity.class);
   open.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK|Intent.FLAG_ACTIVITY_CLEAR_TOP);
   int flags=PendingIntent.FLAG_UPDATE_CURRENT;
   if(Build.VERSION.SDK_INT>=23)flags|=PendingIntent.FLAG_IMMUTABLE;
   PendingIntent pi=PendingIntent.getActivity(this,71,open,flags);
   Notification.Builder b=Build.VERSION.SDK_INT>=26
    ?new Notification.Builder(this,"spacesfav"):new Notification.Builder(this);
   b.setSmallIcon(android.R.drawable.stat_notify_chat)
    .setContentTitle("🔴 @"+s[1]+" ξεκίνησε Space")
    .setContentText((s[5].isEmpty()?"":s[5]+" · ")+"👥 "+s[4]+" ακροατές")
    .setContentIntent(pi).setAutoCancel(true);
   nm.notify(7100+Math.abs(key.hashCode()%400),b.build());
   Toast.makeText(this,"🔴 @"+s[1]+" είναι live τώρα στα Spaces",
    Toast.LENGTH_LONG).show();
  }catch(Exception e){}
 }
 // check favourite users ~every 3 min while launcher is open;
 // notify once per Space when a favourite goes live
 void mmCheckFavSpaces(){
  if(mmFavChecking)return;
  if(System.currentTimeMillis()-mmFavCheckAt<3*60*1000)return;
  Set<String> favs=mmSpaceFavs();if(favs.isEmpty())return;
  mmFavCheckAt=System.currentTimeMillis();mmFavChecking=true;
  List<String> todo=new ArrayList<>();
  for(String u:favs){
   boolean known=false;
   for(String[] sp2:mmSpaces)if(sp2[1].equalsIgnoreCase(u))known=true;
   if(!known)todo.add(u);
  }
  if(todo.isEmpty()){mmFavChecking=false;return;}
  final int[] left={todo.size()};
  for(String u:todo){
   mmSpaceByUser(u,det->{
    if(det!=null){
     boolean exists=false;
     for(String[] sp2:mmSpaces)if(sp2[0].equals(det[0]))exists=true;
     if(!exists)mmSpaces.add(0,det);
     mmNotifyFavLive(det);
     if(wSpaces!=null)wSpaces.setText(bcColored(spacesWidgetBody()));
    }
    if(--left[0]<=0)mmFavChecking=false;
   });
  }
 }
 List<String[]> mmPodFavs(){
  List<String[]> out=new ArrayList<>();
  try{JSONArray a=new JSONArray(sp.getString("podFavs","[]"));
   for(int i=0;i<a.length();i++){JSONArray r=a.optJSONArray(i);
    if(r!=null&&r.length()>=4)out.add(new String[]{r.optString(0),r.optString(1),
     r.optString(2),r.optString(3),r.length()>4?r.optString(4):"",
     r.length()>5?r.optString(5):""});}
  }catch(Exception e){}
  return out;
 }
 boolean mmIsPodFav(String feed){
  for(String[] f:mmPodFavs())if(f[2].equals(feed))return true;return false;
 }
 void mmTogglePodFav(String[] pod){
  List<String[]> l=mmPodFavs();boolean removed=false;
  for(int i=l.size()-1;i>=0;i--)if(l.get(i)[2].equals(pod[2])){l.remove(i);removed=true;}
  if(!removed)l.add(0,pod);
  JSONArray a=new JSONArray();
  for(String[] f:l)a.put(new JSONArray(Arrays.asList(f)));
  sp.edit().putString("podFavs",a.toString()).apply();
  Toast.makeText(this,removed?"Αφαιρέθηκε από αγαπημένα podcast":"❤️ «"+pod[0]+"» στα αγαπημένα",
   Toast.LENGTH_SHORT).show();
 }
 // v7.12 podcast categories (balanced for everyone, sports
 // strong): iTunes GR search terms + Greek genre keywords.
 // Verified live 16/12: Αθλητικά 19, Ειδήσεις 29, Κωμωδία 10,
 // Ιστορία 11, True Crime 14, Υγεία 7, Τεχνολογία 3,
 // Πολιτισμός 38 Greek results with feedUrl.
 String[][] mmPodCats(){
  return new String[][]{
   {"⚽ Αθλητικά","αθλητικά podcast|Pick 'n' Popa|Ζοσιμάρ|Betarades|ποδόσφαιρο podcast|μπάσκετ podcast|The Pub Tales|Calcio Sbagliato","Αθλητ|Ποδόσφαιρο|Μπάσκετ|Φούτμπολ|Sports|Soccer|Basketball"},
   {"📰 Ειδήσεις","ειδήσεις podcast ελληνικά|Καθημερινή podcast|LIFO podcast","ειδήσεις|Ειδήσεις|Πολιτική|News"},
   {"😂 Κωμωδία","κωμωδία podcast ελληνικά|χιούμορ podcast","Κωμωδία|Comedy"},
   {"🏛 Ιστορία","ιστορία podcast ελληνικά","Ιστορία|History"},
   {"🔪 True Crime","true crime ελληνικά podcast|έγκλημα podcast","εγκλήματα|True Crime"},
   {"❤️ Υγεία","υγεία podcast ελληνικά|ψυχολογία podcast","Υγεία|Ψυχική|Διατροφή|Health"},
   {"💻 Τεχνολογία","τεχνολογία podcast ελληνικά","Τεχνολογία|Technology"},
   {"🎭 Πολιτισμός","πολιτισμός podcast ελληνικά|βιβλίο podcast|κινηματογράφος podcast","Τέχνες|Βιβλία|πολιτισμός|Arts"}};
 }
 void mmLoadPods(String query,Runnable done){
  if(query==null||query.trim().isEmpty())
   mmLoadPodsTerms(new String[]{"ελληνικά podcast","LIFO podcast","Καθημερινή podcast","ιστορία ελληνικά podcast"},"",done);
  else mmLoadPodsTerms(new String[]{query.trim()},"",done);
 }
 void mmLoadPodsTerms(final String[] terms,final String genreKeys,Runnable done){
  new Thread(()->{
   List<String[]> out=new ArrayList<>();Set<String> seen=new HashSet<>();
   String[] gk=genreKeys.isEmpty()?new String[0]:genreKeys.split("\\|");
   for(String term:terms){
    try{
     String url="https://itunes.apple.com/search?term="+URLEncoder.encode(term,"UTF-8")
      +"&media=podcast&entity=podcast&country=GR&lang=el_gr&limit=25";
     JSONObject d=new JSONObject(mmHttp(url,"GET","",null));
     JSONArray arr=d.optJSONArray("results");if(arr==null)continue;
     for(int i=0;i<arr.length();i++){JSONObject o=arr.optJSONObject(i);if(o==null)continue;
      String feed=o.optString("feedUrl","");if(feed.isEmpty()||seen.contains(feed))continue;
      String name=o.optString("collectionName",""),artist=o.optString("artistName","");
      String genres=o.optString("primaryGenreName","");
      JSONArray ga=o.optJSONArray("genres");
      if(ga!=null)for(int j=0;j<ga.length();j++)genres+=" "+ga.optString(j,"");
      boolean genreOk=gk.length==0;
      for(String k:gk)if(genres.contains(k))genreOk=true;
      boolean greek=(name+artist).matches(".*[\\u0370-\\u03FF].*");
      boolean named=term.length()>3&&(name.toLowerCase(Locale.ROOT)
       .contains(term.toLowerCase(Locale.ROOT).replace("'",""))
       ||term.contains("Popa")&&name.contains("Popa")
       ||term.contains("Ζοσιμάρ")&&name.contains("Ζοσιμάρ")
       ||term.contains("Betarades")&&name.contains("Betarades")
       ||term.contains("Pub Tales")&&name.contains("Pub Tales")
       ||term.contains("Calcio")&&name.contains("Calcio"));
      if(!genreOk&&!named)continue;
      if(gk.length>0&&!greek&&!named)continue;
      seen.add(feed);
      out.add(new String[]{name,artist,feed,o.optString("artworkUrl100",""),
       o.optString("primaryGenreName",""),o.optString("releaseDate","")});}
    }catch(Exception e){}
   }
   // v7.21: channels newest-episode first (iTunes releaseDate)
   List<String[]> sorted=new ArrayList<>(out);
   for(String[] f:mmPodFavs()){boolean exists=false;
    for(String[] pp:sorted)if(pp[2].equals(f[2]))exists=true;
    if(!exists)sorted.add(f);}
   Collections.sort(sorted,(x,y)->(y.length>5?y[5]:"")
    .compareTo(x.length>5?x[5]:""));
   final List<String[]> fo=sorted;
   runOnUiThread(()->{mmPods=fo;if(done!=null)done.run();});
  }).start();
 }
 String mmTag(String xml,String tag){
  try{
   java.util.regex.Matcher m=java.util.regex.Pattern.compile(
    "<"+tag+"[^>]*>(?:<!\\[CDATA\\[)?(.*?)(?:\\]\\]>)?</"+tag+">",
    java.util.regex.Pattern.DOTALL).matcher(xml);
   if(m.find())return m.group(1).replaceAll("<[^>]+>","")
    .replace("&amp;","&").replace("&quot;","\"").replace("&#39;","'")
    .replace("&lt;","<").replace("&gt;",">").trim();
  }catch(Exception e){}
  return "";
 }
 void mmLoadEpisodes(String[] pod,Runnable done){
  new Thread(()->{
   List<String[]> out=new ArrayList<>();
   try{
    String xml=mmHttp(pod[2],"GET","",null);
    java.util.regex.Matcher m=java.util.regex.Pattern.compile(
     "<item>(.*?)</item>",java.util.regex.Pattern.DOTALL).matcher(xml);
    while(m.find()&&out.size()<200){
     String it=m.group(1);
     java.util.regex.Matcher enc=java.util.regex.Pattern.compile(
      "<enclosure[^>]+url=\"([^\"]+)\"").matcher(it);
     if(!enc.find())continue;
     String date=mmTag(it,"pubDate");
     long epoch=0;
     try{epoch=new SimpleDateFormat("EEE, dd MMM yyyy HH:mm:ss Z",Locale.US)
       .parse(date.trim()).getTime();}catch(Exception e2){
      try{epoch=new SimpleDateFormat("EEE, dd MMM yyyy HH:mm:ss zzz",Locale.US)
       .parse(date.trim()).getTime();}catch(Exception e3){}}
     if(epoch>0)date=new SimpleDateFormat("dd/MM/yyyy",Locale.US)
       .format(new Date(epoch));
     else if(date.length()>16)date=date.substring(5,16);
     out.add(new String[]{mmTag(it,"title"),date,
      mmTag(it,"itunes:duration"),enc.group(1).replace("&amp;","&"),
      String.valueOf(epoch)});
    }
   }catch(Exception e){}
   // v7.12 newest episode first, explicitly by date desc
   Collections.sort(out,(x,y)->{
    long ex=0,ey=0;
    try{ex=Long.parseLong(x[4]);}catch(Exception e){}
    try{ey=Long.parseLong(y[4]);}catch(Exception e){}
    return Long.compare(ey,ex);});
   while(out.size()>60)out.remove(out.size()-1);
   final List<String[]> fo=out;
   runOnUiThread(()->{mmEps=fo;mmPodFeed=pod[2];mmPodName=pod[0];
    mmPodArt=pod.length>3?pod[3]:"";
    if(done!=null)done.run();});
  }).start();
 }
 void mmSavePos(){
  if(!mmKind.equals("pod")||mmUrl.isEmpty()||mmPlayer==null)return;
  try{int pos=mmPlayer.getCurrentPosition();int dur=mmPlayer.getDuration();
   JSONObject o=new JSONObject(sp.getString("podPos","{}"));
   if(dur>0&&pos>dur-15000)o.remove(mmUrl);else o.put(mmUrl,pos);
   if(o.length()>80){Iterator<String> it=o.keys();if(it.hasNext())o.remove(it.next());}
   sp.edit().putString("podPos",o.toString()).apply();
  }catch(Exception e){}
 }
 int mmSavedPos(String url){
  try{return new JSONObject(sp.getString("podPos","{}")).optInt(url,0);}
  catch(Exception e){return 0;}
 }
 void mmStop(){
  mmGen++;mmSavePos();
  if(mmTick!=null){mmHandler.removeCallbacks(mmTick);mmTick=null;}
  if(mmPlayer!=null){try{mmPlayer.stop();}catch(Exception e){}
   try{mmPlayer.release();}catch(Exception e){}mmPlayer=null;}
  if(mmTrack!=null){try{mmTrack.pause();mmTrack.flush();mmTrack.stop();
   mmTrack.release();}catch(Exception e){}mmTrack=null;}
  mmPendingSpaceUrl=null;
  if(mmWeb!=null)mmWeb.post(()->{try{mmWeb.evaluateJavascript(
   "if(window.mmStop)mmStop();",null);}catch(Exception e){}});
  mmPlaying=false;mmPaused=false;mmKind="";mmTitle="";mmUrl="";mmArt="";releaseAudioFocusIfIdle();
  if(mmUiRefresh!=null)mmUiRefresh.run();
  refreshPodTile();updatePinnedPlayer(); // v7.28
 }
 void refreshPodTile(){
  runOnUiThread(()->{
   if(widgetRow==null)return;
   if(!loadWidgetOrder().contains("podcast")
     &&!loadWidgetOrder().contains("spaces"))return;
   View f=getCurrentFocus();String tag=f!=null&&f.getTag() instanceof String
    ?(String)f.getTag():"";
   boolean refocus=tag.equals("widget:podcast")||tag.startsWith("pod:");
   renderWidgets(refocus?"podcast":null,refocus);
  });
 }
 void mmTogglePause(){
  if(!mmPlaying)return;
  if(mmPaused)requestAudioFocus(); // v7.68 resume takes focus back
  if(mmKind.equals("space")){
   mmPaused=!mmPaused;
   if(mmWeb!=null)mmWeb.post(()->{try{mmWeb.evaluateJavascript(
    mmPaused?"if(window.mmPause)mmPause();":"if(window.mmResume)mmResume();",
    null);}catch(Exception e){}});
  }else if(mmPlayer!=null){
   if(mmPaused){mmPlayer.start();mmPaused=false;}
   else{mmPlayer.pause();mmPaused=true;mmSavePos();}
  }else return;
  if(mmUiRefresh!=null)mmUiRefresh.run();
  if(mmInfoRefresh!=null)mmInfoRefresh.run();
  refreshPodTile();updatePinnedPlayer(); // v7.28
 }
 void mmPlayUrl(String kind,String title,String url,int seekMs){
  if(radioPlaying)stopRadio();
  mmStop();final int gen=++mmGen;
  mmKind=kind;mmTitle=title;mmUrl=url;mmPlaying=true;mmPaused=false;requestAudioFocus();
  if(kind.equals("pod"))mmArt=mmPodArt;
  if(mmUiRefresh!=null)mmUiRefresh.run();
  refreshPodTile();
  new Thread(()->{
   try{
    // v7.16: podcast path reverted EXACTLY to v7.12, which
    // played fine on the Mi Box. The v7.13 "clean audio" change
    // (audio attributes/focus/aux/wake + setDataSource with UA
    // headers) broke playback entirely (user 16/12: toast
    // «Δεν έπαιξε — δοκιμάστε ξανά» on Pick 'n' Popa).
    android.media.MediaPlayer mp=new android.media.MediaPlayer();
    mp.setAudioStreamType(android.media.AudioManager.STREAM_MUSIC);
    mp.setDataSource(url);
    mp.setOnErrorListener((m,w,e)->{runOnUiThread(()->{
     if(gen==mmGen){Toast.makeText(this,"⚠ Δεν έπαιξε — δοκιμάστε ξανά",
      Toast.LENGTH_LONG).show();mmStop();}});return true;});
    mp.setOnCompletionListener(m->runOnUiThread(()->{if(gen==mmGen)mmStop();}));
    mp.prepare();
    if(seekMs>5000&&mp.getDuration()>seekMs+10000)mp.seekTo(seekMs);
    mp.start();
    synchronized(this){
     if(gen==mmGen&&mmPlaying)mmPlayer=mp;
     else{try{mp.stop();}catch(Exception e){}try{mp.release();}catch(Exception e){}}
    }
    runOnUiThread(()->{if(gen==mmGen&&mmUiRefresh!=null)mmUiRefresh.run();});
   }catch(Exception e){
    runOnUiThread(()->{if(gen==mmGen){
     Toast.makeText(this,"⚠ Δεν έπαιξε — δοκιμάστε ξανά",Toast.LENGTH_LONG).show();
     mmStop();}});
   }
  }).start();
  startMmTick();
 }
 void startMmTick(){
  if(mmTick!=null)mmHandler.removeCallbacks(mmTick);
  mmTick=new Runnable(){public void run(){
   if(!mmPlaying){mmTick=null;updatePinnedPlayer();return;}
   if(mmKind.equals("pod")){
    if(System.currentTimeMillis()%5000<1000)mmSavePos();
    if(mmInfoRefresh!=null)mmInfoRefresh.run();
    updatePodTileRemain();
   }
   updatePinnedPlayer(); // v7.28 pinned bar stays current
   mmHandler.postDelayed(this,1000);}};
  mmHandler.postDelayed(mmTick,1000);
 }
 void updatePodTileRemain(){
  if(podTileRemain==null||mmPlayer==null||!mmKind.equals("pod"))return;
  try{int pos=mmPlayer.getCurrentPosition(),dur=mmPlayer.getDuration();
   podTileRemain.setText((mmPaused?"⏸ ":"🔴 ")+"απομένουν "
    +mmFmtTime(Math.max(0,dur-pos))+" · "+mmFmtTime(pos)+" / "+mmFmtTime(dur));
   if(podTilePause!=null)podTilePause.setText(mmPaused?"▶ Συνέχεια":"⏸ Παύση");
  }catch(Exception e){}
 }
 void mmPlaySpace(String[] s){
  if(mmPlaying&&mmKind.equals("space")&&mmTitle.equals("@"+s[1])){
   mmTogglePause();return;
  }
  mmSpaceTopic=s[5]==null?"":s[5];mmSpaceListeners=s[4]==null?"":s[4];
  Toast.makeText(this,"⏳ Συνδέεται στο Space @"+s[1]+"…",Toast.LENGTH_SHORT).show();
  new Thread(()->{
   String stream="";
   try{
    String mediaKey=s[6];
    if(mediaKey==null||mediaKey.isEmpty()){
     String[] det=mmSpaceDetails(s[0]);if(det!=null)mediaKey=det[6];}
    Map<String,String> h=mmXHdr();h.put("x-periscope-user-agent","Twitter/m5");
    JSONObject d=new JSONObject(mmHttp(
     "https://api.twitter.com/1.1/live_video_stream/status/"
     +URLEncoder.encode(mediaKey,"UTF-8"),"GET","",h));
    JSONObject src=d.optJSONObject("source");
    if(src!=null)stream=src.optString("location","");
   }catch(Exception e){}
   final String fs=stream;
   runOnUiThread(()->{
    if(fs.isEmpty())Toast.makeText(this,"⚠ Το stream δεν είναι διαθέσιμο",
     Toast.LENGTH_LONG).show();
    else mmPlaySpaceStream("@"+s[1],fs);});
  }).start();
 }
 // v7.13 Spaces playback: native paths failed on the Mi Box
 // twice (v7.11 MediaPlayer HLS stopped almost immediately;
 // v7.12 own MediaCodec AAC segment decoder gave no sound at
 // all, user test 16/12). The standalone X Greek Spaces app
 // plays on the same box through a WebView + hls.js (MSE), so
 // the launcher now reuses exactly that proven path: hidden
 // 2x2 WebView, base https://x.com/, hls.min.js served from
 // assets via shouldInterceptRequest, liveSyncDurationCount 3.
 // Plain Greek stage diagnostics (σύνδεση/ροή/αποκωδικοποίηση/
 // παίζει + hls error detail) show in the panel info line so a
 // screenshot tells us exactly where it stops.
 public class MmBridge{
  @JavascriptInterface public void stage(final String st){
   runOnUiThread(()->{
    mmDiag=st;
    if(mmInfoRefresh!=null)mmInfoRefresh.run();
    if(wSpaces!=null)wSpaces.setText(bcColored(spacesWidgetBody()));
   });
  }
 }
 void ensureMmWeb(){
  if(mmWeb!=null)return;
  mmWeb=new WebView(this);
  WebSettings ws=mmWeb.getSettings();
  ws.setJavaScriptEnabled(true);
  ws.setDomStorageEnabled(true);
  ws.setMediaPlaybackRequiresUserGesture(false);
  ws.setAllowFileAccess(true);
  mmWeb.setFocusable(false);mmWeb.setFocusableInTouchMode(false);
  mmWeb.setAlpha(0.01f);
  mmWeb.addJavascriptInterface(new MmBridge(),"MmBridge");
  mmWeb.setWebViewClient(new WebViewClient(){
   public WebResourceResponse shouldInterceptRequest(WebView v,String url){
    if(url!=null&&url.contains("hls.min.js")){
     try{return new WebResourceResponse("text/javascript","UTF-8",
      getAssets().open("hls.min.js"));}catch(Exception e){}
    }
    return null;
   }
   public void onPageFinished(WebView v,String url){
    mmWebReady=true;
    if(mmPendingSpaceUrl!=null){
     String u=mmPendingSpaceUrl;mmPendingSpaceUrl=null;
     mmWebPlay(u);
    }
   }
  });
  String html="<!doctype html><html><head><meta charset='utf-8'></head><body>"
   +"<audio id='a'></audio>"
   +"<script src='https://x.com/hls.min.js'></script>"
   +"<script>"
   +"var hls=null,a=document.getElementById('a');"
   +"function st(s){try{MmBridge.stage(s)}catch(e){}}"
   +"a.addEventListener('playing',function(){st('▶ παίζει')});"
   +"a.addEventListener('waiting',function(){st('⏳ φόρτωση ροής…')});"
   +"a.addEventListener('error',function(){st('⚠ σφάλμα ήχου: '+(a.error?a.error.code:'?'))});"
   +"window.mmPlay=function(u){"
   +" st('⏳ σύνδεση στη ροή…');"
   +" if(hls){try{hls.destroy()}catch(e){}hls=null}"
   +" if(window.Hls&&Hls.isSupported()){"
   +"  hls=new Hls({liveSyncDurationCount:3});"
   +"  hls.on(Hls.Events.MANIFEST_PARSED,function(){st('⏳ αποκωδικοποίηση…');a.play().catch(function(e){st('⚠ δεν ξεκίνησε: '+e.message)})});"
   +"  hls.on(Hls.Events.FRAG_LOADED,function(){if(a.paused)st('⏳ αποκωδικοποίηση…')});"
   +"  hls.on(Hls.Events.ERROR,function(e,d){"
   +"   st('⚠ '+(d.fatal?'σοβαρό ':'')+'σφάλμα ροής: '+d.type+' / '+d.details"
   +"     +(d.response?' (HTTP '+d.response.code+')':''));"
   +"   if(d.fatal&&d.type===Hls.ErrorTypes.NETWORK_ERROR){st('⏳ επανασύνδεση ροής…');hls.startLoad()}"
   +"   else if(d.fatal&&d.type===Hls.ErrorTypes.MEDIA_ERROR){st('⏳ ανάκτηση ήχου…');hls.recoverMediaError()}"
   +"  });"
   +"  hls.loadSource(u);hls.attachMedia(a);"
   +" }else{st('⏳ απευθείας ροή…');a.src=u;a.play().catch(function(e){st('⚠ δεν ξεκίνησε: '+e.message)})}"
   +"};"
   +"window.mmPause=function(){a.pause();st('⏸ παύση')};"
   +"window.mmResume=function(){a.play().catch(function(){});st('▶ παίζει')};"
   +"window.mmStop=function(){if(hls){try{hls.destroy()}catch(e){}hls=null}"
   +" a.pause();a.removeAttribute('src');a.load()};"
   +"</script></body></html>";
  try{
   ViewGroup content=(ViewGroup)findViewById(android.R.id.content);
   FrameLayout.LayoutParams lp=new FrameLayout.LayoutParams(dp(2),dp(2));
   lp.gravity=Gravity.BOTTOM|Gravity.END;
   content.addView(mmWeb,lp);
  }catch(Exception e){}
  mmWeb.loadDataWithBaseURL("https://x.com/",html,"text/html","UTF-8",null);
 }
 void mmWebPlay(String url){
  if(mmWeb==null)return;
  mmWeb.post(()->{try{mmWeb.evaluateJavascript(
   "if(window.mmPlay)mmPlay("+JSONObject.quote(url)+");"
   +"else MmBridge.stage('⚠ ο player δεν φορτώθηκε');",null);}
   catch(Exception e){}});
 }
 void mmPlaySpaceStream(String title,String playlistUrl){
  if(radioPlaying)stopRadio();
  mmStop();final int gen=++mmGen;
  mmKind="space";mmTitle=title;mmUrl=playlistUrl;mmPlaying=true;mmPaused=false;requestAudioFocus();
  mmDiag="⏳ σύνδεση…";
  if(mmUiRefresh!=null)mmUiRefresh.run();
  refreshPodTile();startMmTick();
  ensureMmWeb();
  if(mmWebReady)mmWebPlay(playlistUrl);
  else mmPendingSpaceUrl=playlistUrl;
  // watchdog: if still not playing after 25s, say the stage plainly
  mmHandler.postDelayed(()->{
   if(gen==mmGen&&mmPlaying&&mmKind.equals("space")
     &&!mmDiag.contains("παίζει")&&!mmPaused){
    Toast.makeText(this,"⚠ Το Space δεν έδωσε ήχο ακόμη — στάδιο: "+mmDiag,
     Toast.LENGTH_LONG).show();
    if(mmInfoRefresh!=null)mmInfoRefresh.run();
   }
  },25000);
 }
 String mmFmtTime(int ms){
  if(ms<0)ms=0;int sec=ms/1000;
  return String.format(Locale.ROOT,"%d:%02d",sec/60,sec%60);
 }
 String mmNowLabel(){
  if(!mmPlaying)return mmDiag.isEmpty()?"":"⚠ "+mmDiag;
  String base=(mmPaused?"⏸ ":"🔴 ")+mmTitle;
  if(mmKind.equals("space")){
   // v7.15 (user): topic + listener count, not only @handle;
   // refresh count/topic from the live list when available
   for(String[] sp2:mmSpaces)
    if(mmTitle.equals("@"+sp2[1])){
     if(!sp2[5].isEmpty())mmSpaceTopic=sp2[5];
     if(!sp2[4].isEmpty())mmSpaceListeners=sp2[4];}
   if(!mmSpaceTopic.isEmpty())base+=" · "+mmSpaceTopic;
   if(!mmSpaceListeners.isEmpty())base+=" · 👥 "+mmSpaceListeners;
   if(!mmDiag.isEmpty()&&!mmDiag.contains("παίζει"))base+=" · "+mmDiag;
  }
  if(mmKind.equals("pod")&&mmPlayer!=null){
   try{base+=" · "+mmFmtTime(mmPlayer.getCurrentPosition())
    +" / "+mmFmtTime(mmPlayer.getDuration());}catch(Exception e){}
  }
  return base;
 }
 void mmLoadImg(ImageView iv,String url){
  if(url==null||url.isEmpty())return;
  Bitmap b=mmImgCache.get(url);if(b!=null){iv.setImageBitmap(b);return;}
  new Thread(()->{
   try{HttpURLConnection c=(HttpURLConnection)new URL(url).openConnection();
    c.setConnectTimeout(8000);c.setReadTimeout(8000);
    Bitmap bmp=BitmapFactory.decodeStream(c.getInputStream());
    if(bmp!=null){mmImgCache.put(url,bmp);
     runOnUiThread(()->iv.setImageBitmap(bmp));}
   }catch(Exception e){}
  }).start();
 }
 // Shared panel shell: chips zone / rows zone / close zone,
 // same D-pad model as the station list (focus search is
 // unreliable on Mi Box, selection is tracked directly).
 interface MmRows{List<View> build();}
 interface MmPick{void pick(int row,boolean isLong);}
 interface MmBack{boolean back();}
 void mmPanel(String title,String subtitle,List<String> chips,MmRows rowsFn,
   java.util.function.IntConsumer chipPick,MmPick pick,MmBack backAction,
   java.util.function.IntConsumer zap){
  Dialog d=glassDialog();
  LinearLayout root=panelRootMm(title,subtitle);
  // v7.28: now-playing player pinned at the top of the panel,
  // OUTSIDE the ScrollView below - scrolling the list can
  // never carry it away («καρφωμένος»).
  TextView info=tv("",16,true,panelFg());info.setPadding(dp(14),dp(8),dp(14),dp(8));makeMarquee(info);
  info.setBackground(glass(false));info.setFocusable(false);info.setClickable(false);
  LinearLayout.LayoutParams infop=new LinearLayout.LayoutParams(-1,-2);
  infop.setMargins(0,dp(4),0,dp(2));root.addView(info,infop);mmInfoView=info;
  TextView upd=tv("",12,false,panelMuted());upd.setPadding(dp(14),0,dp(14),dp(2));
  upd.setVisibility(View.GONE);root.addView(upd);mmUpdatedView=upd;
  android.widget.ProgressBar prog=new android.widget.ProgressBar(this,null,
   android.R.attr.progressBarStyleHorizontal);
  prog.setMax(1000);prog.setVisibility(View.GONE);
  LinearLayout.LayoutParams prp=new LinearLayout.LayoutParams(-1,dp(8));
  prp.setMargins(dp(10),0,dp(10),dp(6));root.addView(prog,prp);
  mmProgress=prog;
  // v7.67: chips wrap onto tidy rows, all visible full screen.
  LinearLayout chipWrap=new LinearLayout(this);
  chipWrap.setOrientation(LinearLayout.VERTICAL);
  chipWrap.setPadding(dp(4),dp(4),dp(4),dp(2));root.addView(chipWrap);
  ScrollView sv=new ScrollView(this);sv.setFillViewport(true);
  LinearLayout list=new LinearLayout(this);list.setOrientation(LinearLayout.VERTICAL);
  list.setPadding(2,4,2,10);sv.addView(list);
  root.addView(sv,new LinearLayout.LayoutParams(-1,0,1));
  LinearLayout foot=panelFooter(d,null);root.addView(foot);
  Button closeBtn=null;
  for(int i=0;i<foot.getChildCount();i++)
   if(foot.getChildAt(i) instanceof Button)closeBtn=(Button)foot.getChildAt(i);
  if(closeBtn!=null)closeBtn.setFocusable(false);
  final Button fClose=closeBtn;
  final int[] zone={1},chipCur={0},rowCur={0};
  final List<View> rowViews=new ArrayList<>();
  final Runnable[] rebuild=new Runnable[1];final Runnable[] paint=new Runnable[1];
  paint[0]=()->{
   mmPanelRowCur=rowCur[0]; // v7.28 selection mirror for auto-refresh
   info.setText(mmNowLabel().isEmpty()?"▶ Δεν παίζει κάτι τώρα":mmNowLabel());
   if(mmInfoRefresh!=null)mmInfoRefresh.run();
   chipWrap.removeAllViews();
   LinearLayout curChipRow=null;int usedChipW=0;
   int availChipW=getResources().getDisplayMetrics().widthPixels-dp(72);
   for(int i=0;i<chips.size();i++){
    Button c=filterChip(chips.get(i),false,zone[0]==0&&chipCur[0]==i);
    c.setTextSize(15);c.setPadding(dp(10),dp(6),dp(10),dp(6));
    c.measure(View.MeasureSpec.UNSPECIFIED,View.MeasureSpec.UNSPECIFIED);
    int cw=c.getMeasuredWidth()+dp(6);
    if(curChipRow==null||usedChipW+cw>availChipW){
     curChipRow=row();chipWrap.addView(curChipRow);usedChipW=0;}
    LinearLayout.LayoutParams cp=new LinearLayout.LayoutParams(-2,dp(44));
    cp.setMargins(0,0,dp(6),dp(6));curChipRow.addView(c,cp);usedChipW+=cw;
   }
   for(int i=0;i<rowViews.size();i++){
    View r=rowViews.get(i);boolean on=zone[0]==1&&i==rowCur[0];
    GradientDrawable g=on?(dark?grad(new int[]{alpha(darken(accent(),16),230),
      alpha(darken(accent(),74),220)},20)
     :grad(new int[]{Color.argb(250,255,255,255),Color.argb(240,214,234,255)},20))
     :grad(new int[]{Color.argb(0,0,0,0),Color.argb(0,0,0,0)},20);
    g.setStroke(on?3:0,Color.WHITE);r.setBackground(g);
    if(on){final View fr=r;sv.post(()->sv.smoothScrollTo(0,Math.max(0,fr.getTop()-dp(8))));}
   }
   if(fClose!=null){
    boolean on=zone[0]==2;
    GradientDrawable g=dark?grad(new int[]{on?alpha(darken(accent(),16),230)
      :Color.argb(120,52,84,140),on?Color.argb(220,38,88,170)
      :Color.argb(105,24,48,92)},24)
     :grad(new int[]{Color.argb(235,255,255,255),Color.argb(220,224,238,255)},24);
    g.setStroke(on?3:1,on?Color.WHITE:Color.argb(95,255,255,255));
    fClose.setBackground(g);
   }
  };
  rebuild[0]=()->{
   rowViews.clear();list.removeAllViews();
   List<View> built=rowsFn.build();
   if(built.isEmpty()){
    TextView t=tv("Τίποτα εδώ ακόμα.",19,false,panelFg());
    t.setPadding(8,16,8,16);list.addView(t);
   }
   for(View v:built){
    LinearLayout.LayoutParams cp=new LinearLayout.LayoutParams(-1,-2);
    cp.setMargins(0,dp(2),0,dp(2));list.addView(v,cp);rowViews.add(v);
   }
   if(mmPanelRestoreRow>=0){rowCur[0]=mmPanelRestoreRow;mmPanelRestoreRow=-1;}
   if(rowCur[0]>=rowViews.size())rowCur[0]=Math.max(0,rowViews.size()-1);
   if(rowCur[0]<0)rowCur[0]=0;
   paint[0].run();
  };
  mmUiRefresh=()->{if(d.isShowing())rebuild[0].run();};
  mmInfoRefresh=()->{
   if(!d.isShowing())return;
   info.setText(mmNowLabel());
   info.setTextSize(mmPlaying&&mmKind.equals("space")?19:16);
   // v7.15 (user): now-playing line gently blinks/pulses
   // while playing («να αναβοσβήνει»); steady on pause/stop
   boolean pulse=mmPlaying&&!mmPaused;
   if(pulse&&mmPulse==null){
    mmPulse=android.animation.ObjectAnimator.ofFloat(info,"alpha",1f,0.45f);
    mmPulse.setDuration(900);
    mmPulse.setRepeatCount(android.animation.ValueAnimator.INFINITE);
    mmPulse.setRepeatMode(android.animation.ValueAnimator.REVERSE);
    mmPulse.start();
   }else if(!pulse&&mmPulse!=null){
    mmPulse.cancel();mmPulse=null;info.setAlpha(1f);
   }
   if(mmPlaying&&mmKind.equals("pod")&&mmPlayer!=null){
    try{int pos=mmPlayer.getCurrentPosition(),dur=mmPlayer.getDuration();
     prog.setVisibility(View.VISIBLE);
     prog.setProgress(dur>0?(int)(1000L*pos/dur):0);
    }catch(Exception e){prog.setVisibility(View.GONE);}
   }else prog.setVisibility(View.GONE);
  };
  mmInfoRefresh.run();
  d.setOnDismissListener(x->{if(mmInfoView==info)mmInfoView=null;
   mmSpacesPanelOpen=false;stopSpacesAutoRefresh(); // v7.28 stop when panel closes
   if(mmUpdatedView==upd)mmUpdatedView=null;
   if(mmPulse!=null){mmPulse.cancel();mmPulse=null;}
   info.setAlpha(1f);
   mmUiRefresh=null;mmInfoRefresh=null;mmProgress=null;});
  rebuild[0].run();
  showPanelBig(d,root);
  final boolean[] okDown={false},longFired={false};
  final Handler longH=new Handler(Looper.getMainLooper());
  final Runnable[] longRun={null};
  d.setOnKeyListener((dialog,code,ev)->{
   if(ev.getAction()==KeyEvent.ACTION_DOWN){
    if(code==KeyEvent.KEYCODE_DPAD_LEFT||code==KeyEvent.KEYCODE_DPAD_RIGHT){
     int dir=code==KeyEvent.KEYCODE_DPAD_RIGHT?1:-1;
     if(zone[0]==0&&!chips.isEmpty()){
      chipCur[0]=Math.max(0,Math.min(chips.size()-1,chipCur[0]+dir));paint[0].run();}
     else if(zone[0]==1&&zap!=null)zap.accept(dir);
     return true;
    }
    if(code==KeyEvent.KEYCODE_DPAD_DOWN){
     if(zone[0]==0)zone[0]=rowViews.isEmpty()?2:1;
     else if(zone[0]==1){if(rowCur[0]<rowViews.size()-1)rowCur[0]++;else zone[0]=2;}
     paint[0].run();return true;
    }
    if(code==KeyEvent.KEYCODE_DPAD_UP){
     if(zone[0]==2)zone[0]=rowViews.isEmpty()?0:1;
     else if(zone[0]==1){if(rowCur[0]>0)rowCur[0]--;else zone[0]=0;}
     paint[0].run();return true;
    }
    if(code==KeyEvent.KEYCODE_BACK){
     if(backAction==null||!backAction.back())d.dismiss();return true;
    }
    if(code==KeyEvent.KEYCODE_DPAD_CENTER||code==KeyEvent.KEYCODE_ENTER){
     if(ev.getRepeatCount()==0){okDown[0]=true;longFired[0]=false;
      longRun[0]=()->{if(!okDown[0])return;longFired[0]=true;
       if(zone[0]==1&&!rowViews.isEmpty())pick.pick(rowCur[0],true);};
      longH.postDelayed(longRun[0],650);
     }
     return true;
    }
   }
   if(ev.getAction()==KeyEvent.ACTION_UP
     &&(code==KeyEvent.KEYCODE_DPAD_CENTER||code==KeyEvent.KEYCODE_ENTER)&&okDown[0]){
    okDown[0]=false;
    if(longRun[0]!=null)longH.removeCallbacks(longRun[0]);
    if(longFired[0]){longFired[0]=false;return true;}
    if(zone[0]==0){if(chipPick!=null&&!chips.isEmpty())chipPick.accept(chipCur[0]);}
    else if(zone[0]==1&&!rowViews.isEmpty())pick.pick(rowCur[0],false);
    else if(zone[0]==2)d.dismiss();
    return true;
   }
   return false;
  });
 }
 void makeMarquee(TextView t){
  t.setSingleLine(true);
  t.setEllipsize(TextUtils.TruncateAt.MARQUEE);
  t.setMarqueeRepeatLimit(-1);
  t.setSelected(true);
 }
 LinearLayout mmRow(String img,String main,String sub,String right){
  LinearLayout card=row();card.setPadding(dp(14),dp(9),dp(14),dp(9));
  card.setGravity(Gravity.CENTER_VERTICAL);
  ImageView iv=new ImageView(this);
  LinearLayout.LayoutParams ip=new LinearLayout.LayoutParams(dp(46),dp(46));
  ip.setMargins(0,0,dp(14),0);card.addView(iv,ip);
  GradientDrawable ig=grad(new int[]{alpha(darken(accent(),10),220),
   alpha(darken(accent(),60),220)},14);iv.setBackground(ig);
  iv.setScaleType(ImageView.ScaleType.CENTER_CROP);
  mmLoadImg(iv,img);
  LinearLayout col=new LinearLayout(this);col.setOrientation(LinearLayout.VERTICAL);
  TextView nm=tv(main,20,true,panelFg());
  nm.setTag("mmTitle");makeMarquee(nm);col.addView(nm);
  if(sub!=null&&!sub.isEmpty()){
   TextView sb=tv(sub,15,false,panelMuted());
   sb.setMaxLines(1);sb.setEllipsize(TextUtils.TruncateAt.END);col.addView(sb);}
  card.addView(col,new LinearLayout.LayoutParams(0,-2,1));
  if(right!=null&&!right.isEmpty()){
   TextView rt=tv(right,16,true,panelFg());card.addView(rt);}
  return card;
 }
 void showSpacesPanel(){
  List<String> chips=Arrays.asList("🔍 @Χρήστης / #θέμα","↻ Ανανέωση","■ Σταμάτημα");
  final boolean[] loading={true};
  mmSpacesPanelOpen=true;mmSpacesQuery=""; // v7.28 auto-refresh scope
  mmPanel("🇬🇷 Ελληνικά Spaces",
   "LIVE · ❤️ αγαπημένοι πρώτοι · παρατεταμένο OK: ❤️ · ◀▶ ζάπινγκ",
   chips,
   ()->{
    List<View> rows=new ArrayList<>();
    if(loading[0]){
     rows.add(mmRow("","⏳ Σαρώνω ελληνικά Spaces…",
      "Ελέγχω ποια είναι live τώρα",""));return rows;}
    if(mmSpaces.isEmpty()){
     rows.add(mmRow("","Κανένα Space live αυτή τη στιγμή",
      (mmScanned.isEmpty()?"":mmScanned+" · ")+"Πατήστε ↻ Ανανέωση σε λίγο",""));
     return rows;}
    Set<String> favs=mmSpaceFavs();
    for(String[] s:mmSpaces){
     boolean fav=favs.contains(s[1].toLowerCase(Locale.ROOT));
     boolean playing=mmPlaying&&mmKind.equals("space")&&mmTitle.equals("@"+s[1]);
     rows.add(mmRow(s[3],
      (playing?(mmPaused?"⏸ ":"🔴 "):"● LIVE ")+(fav?"❤️ ":"")+"@"+s[1]
       +(s[2].isEmpty()?"":" · "+s[2]),
      s[5].isEmpty()?"Χωρίς τίτλο":s[5],
      "👥 "+s[4]));
    }
    return rows;
   },
   chip->{
    if(chip==0){
     showTextInput("🔍 Αναζήτηση Spaces","@χρήστης ή #θέμα ή λέξη…","",txt->{
      String q=txt==null?"":txt.trim();
      if(q.isEmpty())return;
      if(q.startsWith("@")||q.matches("[A-Za-z0-9_]{1,30}")){
       String user=mmCleanHandle(q);
       if(user.isEmpty()){
        Toast.makeText(this,"Γράψτε έγκυρο @χρήστη, π.χ. @ourg1os",
         Toast.LENGTH_LONG).show();return;}
       if(!mmSpaceFavs().contains(user.toLowerCase(Locale.ROOT)))
        mmToggleSpaceFav(user);
       loading[0]=true;if(mmUiRefresh!=null)mmUiRefresh.run();
       mmSpaceByUser(user,det->{
        loading[0]=false;
        if(det!=null){
         boolean exists=false;
         for(String[] sp2:mmSpaces)if(sp2[0].equals(det[0]))exists=true;
         if(!exists)mmSpaces.add(0,det);
         Toast.makeText(this,"🔴 @"+det[1]+" είναι live τώρα · 👥 "+det[4],
          Toast.LENGTH_LONG).show();
        }else{
         Toast.makeText(this,"@"+user+" δεν είναι live αυτή τη στιγμή. "
          +"Μπήκε στους αγαπημένους και θα ειδοποιηθείτε όταν ξεκινήσει Space.",
          Toast.LENGTH_LONG).show();
        }
        if(mmUiRefresh!=null)mmUiRefresh.run();
       });
      }else{
       mmSpacesQuery=q; // v7.28 auto-refresh re-runs this search
       loading[0]=true;if(mmUiRefresh!=null)mmUiRefresh.run();
       mmSearchSpaces(q,()->{loading[0]=false;
        if(mmSpaces.isEmpty())
         Toast.makeText(this,"Κανένα live Space για «"+q+"» αυτή τη στιγμή",
          Toast.LENGTH_LONG).show();
        if(mmUiRefresh!=null)mmUiRefresh.run();});
      }
     });
    }
    else if(chip==1){mmSpacesQuery="";loading[0]=true;if(mmUiRefresh!=null)mmUiRefresh.run();
     mmLoadSpaces(()->{loading[0]=false;if(mmUiRefresh!=null)mmUiRefresh.run();});}
    else mmStop();
   },
   (row,isLong)->{
    if(loading[0]||row>=mmSpaces.size())return;
    String[] s=mmSpaces.get(row);
    if(isLong){mmToggleSpaceFav(s[1]);
     Collections.sort(mmSpaces,(x,y)->{
      Set<String> favs=mmSpaceFavs();
      boolean fx=favs.contains(x[1].toLowerCase(Locale.ROOT));
      boolean fy=favs.contains(y[1].toLowerCase(Locale.ROOT));
      if(fx!=fy)return fx?-1:1;
      return Integer.parseInt(y[4])-Integer.parseInt(x[4]);});
     if(mmUiRefresh!=null)mmUiRefresh.run();}
    else mmPlaySpace(s);
   },
   null,
   dir->{
    if(mmSpaces.isEmpty())return;
    int cur=-1;
    for(int i=0;i<mmSpaces.size();i++)
     if(mmTitle.equals("@"+mmSpaces.get(i)[1]))cur=i;
    int nxt=cur<0?0:(cur+dir+mmSpaces.size())%mmSpaces.size();
    mmPlaySpace(mmSpaces.get(nxt));
   });
  mmLoadSpaces(()->{loading[0]=false;if(mmUiRefresh!=null)mmUiRefresh.run();});
  startSpacesAutoRefresh(); // v7.28 every 2.5 min while panel open
 }
 void showPodcastPanel(){
  final boolean[] loading={true},epMode={false};
  final String[] query={""};
  List<String> chips=new ArrayList<>(Arrays.asList("🔍 Αναζήτηση","★ Δημοφιλή"));
  for(String[] cat:mmPodCats())chips.add(cat[0]);
  chips.addAll(Arrays.asList("⏪ 30″","⏸/▶","⏩ 30″","■"));
  final int catCount=mmPodCats().length;
  mmPanel("🎙️ Ελληνικά Podcast",
   "ΚΑΤΗΓΟΡΙΕΣ · ΑΝΑΖΗΤΗΣΗ · ΝΕΟΤΕΡΟ ΕΠΕΙΣΟΔΙΟ ΠΡΩΤΑ · ΠΑΡΑΤΕΤΑΜΕΝΟ OK: ❤️ · ◀▶ ∓30″",
   chips,
   ()->{
    List<View> rows=new ArrayList<>();
    if(loading[0]){
     rows.add(mmRow("","⏳ Φόρτωση…","",""));return rows;}
    if(epMode[0]){
     if(mmEps.isEmpty()){
      rows.add(mmRow("","Κανένα επεισόδιο βρέθηκε",
       "«"+mmPodName+"» · Πίσω για λίστα podcast",""));return rows;}
     for(String[] ep:mmEps){
      boolean playing=mmPlaying&&mmKind.equals("pod")&&mmUrl.equals(ep[3]);
      int pos=mmSavedPos(ep[3]);
      rows.add(mmRow("",(playing?(mmPaused?"⏸ ":"🔴 "):"▶ ")+ep[0],
       mmPodName+(pos>5000&&!playing?" · συνέχεια από "+mmFmtTime(pos):""),
       (ep[1].isEmpty()?"":ep[1]+"  ")+ep[2]));
     }
     return rows;
    }
    if(mmPods.isEmpty()){
     rows.add(mmRow("","Κανένα podcast βρέθηκε",
      "Δοκιμάστε άλλη αναζήτηση",""));return rows;}
    for(String[] p:mmPods){
     String sub=p[1];
     if(p.length>5&&p[5].length()>=10)
      sub+=(sub.isEmpty()?"":" · ")+"νεότερο "+p[5].substring(8,10)
       +"/"+p[5].substring(5,7)+"/"+p[5].substring(0,4);
     rows.add(mmRow(p[3],(mmIsPodFav(p[2])?"❤️ ":"")+p[0],sub,"›"));
    }
    return rows;
   },
   chip->{
    if(chip==0){
     showTextInput("🔍 Αναζήτηση podcast","Όνομα podcast…",query[0],txt->{
      query[0]=txt;epMode[0]=false;loading[0]=true;
      if(mmUiRefresh!=null)mmUiRefresh.run();
      mmLoadPods(txt,()->{loading[0]=false;
       if(mmUiRefresh!=null)mmUiRefresh.run();});
     });
    }
    else if(chip==1){query[0]="";epMode[0]=false;loading[0]=true;
     if(mmUiRefresh!=null)mmUiRefresh.run();
     mmLoadPods("",()->{loading[0]=false;if(mmUiRefresh!=null)mmUiRefresh.run();});}
    else if(chip>=2&&chip<2+catCount){
     String[] cat=mmPodCats()[chip-2];
     query[0]=cat[0];epMode[0]=false;loading[0]=true;
     if(mmUiRefresh!=null)mmUiRefresh.run();
     mmLoadPodsTerms(cat[1].split("\\|"),cat[2],
      ()->{loading[0]=false;if(mmUiRefresh!=null)mmUiRefresh.run();});}
    else if(chip==2+catCount||chip==4+catCount){
     if(mmPlayer!=null&&mmKind.equals("pod")){
      try{int pos=mmPlayer.getCurrentPosition()
       +(chip==2+catCount?-30000:30000);
       mmPlayer.seekTo(Math.max(0,pos));}catch(Exception e){}
      if(mmInfoRefresh!=null)mmInfoRefresh.run();}
    }
    else if(chip==3+catCount)mmTogglePause();
    else if(chip==5+catCount)mmStop();
   },
   (row,isLong)->{
    if(loading[0])return;
    if(epMode[0]){
     if(row>=mmEps.size())return;
     String[] ep=mmEps.get(row);
     if(isLong)return;
     if(mmPlaying&&mmKind.equals("pod")&&mmUrl.equals(ep[3])){
      mmTogglePause();return;
     }
     mmPlayUrl("pod",ep[0],ep[3],mmSavedPos(ep[3]));
     return;
    }
    if(row>=mmPods.size())return;
    String[] p=mmPods.get(row);
    if(isLong){mmTogglePodFav(p);
     if(mmUiRefresh!=null)mmUiRefresh.run();return;}
    loading[0]=true;if(mmUiRefresh!=null)mmUiRefresh.run();
    mmLoadEpisodes(p,()->{loading[0]=false;epMode[0]=true;
     if(mmUiRefresh!=null)mmUiRefresh.run();});
   },
   ()->{
    if(epMode[0]){epMode[0]=false;if(mmUiRefresh!=null)mmUiRefresh.run();return true;}
    return false;
   },
   dir->{
    if(mmPlayer!=null&&mmKind.equals("pod")){
     try{mmPlayer.seekTo(Math.max(0,
      mmPlayer.getCurrentPosition()+dir*30000));}catch(Exception e){}
     if(mmUiRefresh!=null)mmUiRefresh.run();}
   });
  mmLoadPods("",()->{loading[0]=false;if(mmUiRefresh!=null)mmUiRefresh.run();});
 }
 // v7.12 podcast tile while playing: channel artwork, episode,
 // remaining time and pause/resume reachable by D-pad on the
 // home screen; «Λίστα» opens the panel. Long OK = widget menu.
 void podcastPlayingTile(){
  LinearLayout card=new LinearLayout(this);card.setOrientation(LinearLayout.VERTICAL);
  card.setPadding(dp(12),dp(9),dp(12),dp(9));card.setBackground(glass(false));
  LinearLayout head=row();head.setGravity(Gravity.CENTER_VERTICAL);
  ImageView iv=new ImageView(this);
  iv.setScaleType(ImageView.ScaleType.CENTER_CROP);
  GradientDrawable ig=grad(new int[]{Color.rgb(244,114,182),Color.rgb(190,60,130)},14);
  iv.setBackground(ig);
  LinearLayout.LayoutParams ip=new LinearLayout.LayoutParams(dp(44),dp(44));
  ip.setMargins(0,0,dp(10),0);head.addView(iv,ip);
  mmLoadImg(iv,mmArt);
  LinearLayout col=new LinearLayout(this);col.setOrientation(LinearLayout.VERTICAL);
  TextView t=tv("🎙️ "+mmPodName,12,true,dark?Color.argb(225,235,244,255):fg());
  makeMarquee(t);col.addView(t);
  TextView ep=tv(mmTitle,13,false,dark?Color.argb(242,248,251,255):fg());
  makeMarquee(ep);col.addView(ep);
  head.addView(col,new LinearLayout.LayoutParams(0,-2,1));
  card.addView(head);
  podTileRemain=tv("",12,true,Color.rgb(255,209,102));
  podTileRemain.setPadding(0,dp(5),0,dp(4));card.addView(podTileRemain);
  LinearLayout btns=row();
  podTilePause=panelButton(mmPaused?"▶ Συνέχεια":"⏸ Παύση",v->mmTogglePause());
  podTilePause.setTag("pod:pause");podTilePause.setTextSize(13);
  btns.addView(podTilePause,new LinearLayout.LayoutParams(0,dp(38),1));
  Button listBtn=panelButton("Λίστα ›",v->showPodcastPanel());
  listBtn.setTag("pod:list");listBtn.setTextSize(13);
  LinearLayout.LayoutParams lbp=new LinearLayout.LayoutParams(0,dp(38),1);
  lbp.setMargins(dp(8),0,0,0);btns.addView(listBtn,lbp);
  card.addView(btns);
  LinearLayout.LayoutParams p=new LinearLayout.LayoutParams(dp(252),dp(104));
  p.setMargins(dp(6),dp(4),dp(6),dp(4));widgetRow.addView(card,p);
  card.setTag("widget:podcast");
  card.setOnClickListener(v->{if(moveWidgetId!=null){stopWidgetMove();return;}
   mmTogglePause();});
  card.setOnLongClickListener(v->{widgetMenu("podcast");return true;});
  focusFx(card,()->card.setBackground(glass(card.isFocused())));
  updatePodTileRemain();
 }
 String spacesWidgetBody(){
  if(mmPlaying&&mmKind.equals("space"))return (mmPaused?"⏸ ":"🔴 ")+mmTitle
   +(mmDiag.isEmpty()?"":"\n"+mmDiag)+"\nΠατήστε για λίστα live";
  if(!mmSpaces.isEmpty()){
   int a=Math.floorMod(cardTick,mmSpaces.size());
   String[] sp2=mmSpaces.get(a);
   return "🔴 "+mmSpaces.size()+" live τώρα\n@"+sp2[1]+" · 👥 "+sp2[4]
    +(sp2[5].isEmpty()?"":"\n"+sp2[5]);
  }
  return "Ελληνικά Spaces live\nΠατήστε για σάρωση";
 }
 String podcastWidgetBody(){
  if(mmPlaying&&mmKind.equals("pod")){
   String r="";
   try{if(mmPlayer!=null)r="\nαπομένουν "
    +mmFmtTime(Math.max(0,mmPlayer.getDuration()-mmPlayer.getCurrentPosition()));
   }catch(Exception e){}
   return (mmPaused?"⏸ ":"🔴 ")+mmTitle+r;
  }
  List<String[]> favs=mmPodFavs();
  if(!favs.isEmpty()){
   String[] f=favs.get(Math.floorMod(cardTick,favs.size()));
   return "❤️ "+f[0]+"\n"+favs.size()+" αγαπημένα · Πατήστε για επεισόδια";
  }
  return "Ελληνικά podcast\nΑναζήτηση · κατηγορίες · αγαπημένα";
 }

 // v7.45 (user 23/12 «Κανε»): small top-bar status icons, NO
 // letters, discreet but readable, drawn with Canvas (TV fonts
 // lack many emoji glyphs). Green = active, red = inactive.
 // Public build: an app icon (VPN) shows only if that app is
 // installed; no personal defaults. Mix chosen in Settings:
 // VPN / internet / Wi-Fi-Ethernet / Bluetooth / USB / update
 // / storage. Update icon appears only when a newer version is
 // known, storage only when space is low (warnings, not noise).
 // Android cannot reliably say WHICH VPN app is active when
 // several are installed, so Settings lets the user pick the
 // VPN app to watch; green means a VPN connection is active.
 static final int ST_VPN=0,ST_NET=1,ST_LINK=2,ST_BT=3,ST_USB=4,ST_UPD=5,ST_STORE=6;
 static final String[] stKeys={"st_vpn","st_net","st_link","st_bt","st_usb","st_upd","st_store"};
 static final boolean[] stDef={true,true,true,false,false,true,true};
 String[] stNames={"VPN","Ίντερνετ","Wi-Fi / Ethernet","Bluetooth","USB","Ενημέρωση εφαρμογής","Χώρος αποθήκευσης"};
 boolean stOn(int k){return stOnP(sp,k);}
 static boolean stOnP(SharedPreferences p,int k){return p.getBoolean(stKeys[k],stDef[k]);}
 static android.animation.ObjectAnimator boubouBellAnim=null;
 static boolean boubouPending(SharedPreferences p){
  String id=p.getString("boubou_pending_id","");
  if(id.isEmpty())return false;
  long exp=p.getLong("boubou_pending_exp",0);
  return exp<=0||exp>System.currentTimeMillis();
 }
 // v7.54: 🔔 is visible ONLY during the first minute of a
 // notification cycle; then everything turns off by itself
 // and the cycle repeats every 2 minutes while the ping is
 // still pending (user 23/12 23:16).
 static boolean boubouBellVisible(SharedPreferences p){
  if(!boubouPending(p))return false;
  String id=p.getString("boubou_pending_id","");
  if(!p.getBoolean("boubou_on",false)&&!id.startsWith("test-"))return false;
  long cyc=p.getLong("boubou_cycle_at",0);
  long d=System.currentTimeMillis()-cyc;
  return cyc>0&&d>=0&&d<60000L;
 }
 static boolean pillWanted(SharedPreferences p){
  if(boubouBellVisible(p))return true; // 🔔 next to clock, 1st minute only
  if(p.getBoolean("clockoverlay",true))return true;
  for(int k=0;k<7;k++)if(stOnP(p,k))return true;
  return false;}
 static int dpC(Context c,float v){return Math.round(v*c.getResources().getDisplayMetrics().density);}
 String clockFmt(){
  boolean h12=sp.getBoolean("clk12",false),sec=sp.getBoolean("clksec",false);
  return (h12?"h:mm":"HH:mm")+(sec?":ss":"")+(h12?" a":"");}
 int clockSizeSp(){return clockSizeSpP(sp);}
 static int clockSizeSpP(SharedPreferences p){int z=p.getInt("clksize",0);return z==1?16:z==2?12:14;}
 // v7.46: ONE shared pill component for home AND overlay-over-apps,
 // so the two can never draw two clocks on top of each other.
 // Auto-width (wrap_content) + padding, icons 20dp with clear
 // spacing from the clock digits, no clipping.
 static LinearLayout makeStatusPill(Context c,TextView[] clockOut,StatusIcon[] iconsOut){
  LinearLayout bar=new LinearLayout(c);bar.setOrientation(LinearLayout.HORIZONTAL);
  bar.setGravity(Gravity.CENTER);
  bar.setPadding(dpC(c,12),dpC(c,3),dpC(c,12),dpC(c,3));
  GradientDrawable bg=new GradientDrawable();
  bg.setColor(Color.argb(110,10,14,20));bg.setCornerRadius(dpC(c,14));
  bg.setStroke(dpC(c,1),Color.argb(60,180,205,235));
  bar.setBackground(bg);bar.setElevation(70f);
  TextView clk=new TextView(c);clk.setText("");
  clk.setTextSize(clockSizeSpP(c.getSharedPreferences("gr",MODE_PRIVATE)));
  clk.setTypeface(Typeface.create("sans-serif-medium",Typeface.BOLD));
  clk.setTextColor(Color.argb(235,240,246,252));
  clk.setGravity(Gravity.CENTER);clk.setSingleLine(true);
  clk.setIncludeFontPadding(false);
  clk.setPadding(dpC(c,2),dpC(c,1),dpC(c,2),dpC(c,1));
  clk.setShadowLayer(4f,0f,1f,Color.argb(200,0,0,0));
  clk.setFocusable(false);clk.setClickable(false);
  LinearLayout.LayoutParams cp=new LinearLayout.LayoutParams(-2,-2);
  cp.setMargins(0,0,dpC(c,7),0); // clear gap before first icon
  bar.addView(clk,cp);clockOut[0]=clk;
  // v7.52: small 🔔 next to the clock, gently pulsing while a
  // Μπουμπού notification is pending (no sound, no focus steal).
  TextView bell=new TextView(c);bell.setText("🔔");bell.setTextSize(14);
  bell.setGravity(Gravity.CENTER);bell.setSingleLine(true);
  bell.setIncludeFontPadding(false);bell.setVisibility(View.GONE);
  bell.setFocusable(false);bell.setClickable(false);
  bell.setContentDescription("Εκκρεμής ειδοποίηση");
  bell.setTag("boubouBell");
  LinearLayout.LayoutParams bp2=new LinearLayout.LayoutParams(-2,-2);
  bp2.setMargins(0,0,dpC(c,5),0);
  bar.addView(bell,bp2);
  String[] desc={"VPN","Ίντερνετ","Wi-Fi ή Ethernet","Bluetooth","USB",
   "Διαθέσιμη ενημέρωση","Λίγος χώρος αποθήκευσης"};
  for(int k=0;k<7;k++){
   StatusIcon ic=new StatusIcon(c,k);
   ic.setContentDescription(desc[k]);
   ic.setFocusable(false);ic.setClickable(false);
   iconsOut[k]=ic;
   LinearLayout.LayoutParams ip=new LinearLayout.LayoutParams(dpC(c,20),dpC(c,20));
   ip.setMargins(dpC(c,2),0,dpC(c,2),0);
   bar.addView(ic,ip);
  }
  return bar;
 }
 // Refresh clock text + icon visibility/state. Returns true if
 // anything is visible. vpnApps passed in (caller caches the scan).
 static boolean refreshStatusPill(Context c,SharedPreferences p,TextView clk,
   StatusIcon[] icons,LinearLayout bar,List<String[]> apps,boolean iconsToo){
  boolean showClock=p.getBoolean("clockoverlay",true);
  clk.setVisibility(showClock?View.VISIBLE:View.GONE);
  if(showClock){
   clk.setTextSize(clockSizeSpP(p));
   boolean h12=p.getBoolean("clk12",false),sec=p.getBoolean("clksec",false);
   String fmt=(h12?"h:mm":"HH:mm")+(sec?":ss":"")+(h12?" a":"");
   Date now=new Date();
   String t=new SimpleDateFormat(fmt,new Locale("el","GR")).format(now);
   if(p.getBoolean("clkdate",false))
    t=new SimpleDateFormat("EEE d/M",new Locale("el","GR")).format(now)+"  "+t;
   clk.setText(t);
  }
  boolean bellVis=boubouBellVisible(p);
  View bellV=bar.findViewWithTag("boubouBell");
  if(bellV!=null){
   if(bellVis&&bellV.getVisibility()!=View.VISIBLE){
    bellV.setVisibility(View.VISIBLE);bellV.setAlpha(1f);
    try{
     android.animation.ObjectAnimator an=android.animation.ObjectAnimator
      .ofFloat(bellV,"alpha",1f,0.30f);
     an.setDuration(950);
     an.setRepeatMode(android.animation.ValueAnimator.REVERSE);
     an.setRepeatCount(android.animation.ValueAnimator.INFINITE);
     an.setInterpolator(new android.view.animation.AccelerateDecelerateInterpolator());
     if(boubouBellAnim!=null)boubouBellAnim.cancel();
     boubouBellAnim=an;an.start();
    }catch(Exception e){}
   }else if(!bellVis&&bellV.getVisibility()==View.VISIBLE){
    try{if(boubouBellAnim!=null){boubouBellAnim.cancel();boubouBellAnim=null;}}
     catch(Exception e){}
    bellV.setAlpha(1f);bellV.setVisibility(View.GONE);
   }
  }
  if(!iconsToo){
   if(bellVis)bar.setVisibility(View.VISIBLE);
   return bar.getVisibility()==View.VISIBLE;
  }
  boolean anyIcon=false;
  int[] link=new int[1];boolean net=netStateCtx(c,link);
  for(int k=0;k<7;k++){
   StatusIcon ic=icons[k];if(ic==null)continue;
   boolean show=stOnP(p,k),active=false;
   if(k==ST_VPN){
    String pkg=ensureVpnSelection(p,apps);
    show=show&&!pkg.isEmpty();
    active=vpnActiveCtx(c);
    ic.linkKind=0;
   }else if(k==ST_NET){active=net;}
   else if(k==ST_LINK){active=link[0]==1||link[0]==2;ic.linkKind=link[0];}
   else if(k==ST_BT){show=show&&btExists();active=btOn();}
   else if(k==ST_USB){active=usbMountedCtx(c);}
   else if(k==ST_UPD){
    active=!p.getString("upd_avail_tag","").isEmpty();
    show=show&&active;
   }else if(k==ST_STORE){
    active=!storageLowCtx(c);
    show=show&&!active;
   }
   ic.setVisibility(show?View.VISIBLE:View.GONE);
   if(show){anyIcon=true;ic.active=active;ic.invalidate();}
  }
  boolean vis=showClock||anyIcon||bellVis;
  bar.setVisibility(vis?View.VISIBLE:View.GONE);
  return vis;
 }
 void buildTopBar(FrameLayout root){
  TextView[] co=new TextView[1];
  topBar=makeStatusPill(this,co,stIcons);topClock=co[0];
  for(int k=0;k<7;k++){
   final int kind=k;StatusIcon ic=stIcons[k];
   ic.setFocusable(true);ic.setFocusableInTouchMode(false);ic.setClickable(true);
   ic.setOnClickListener(v->stTap(kind));
   focusFx(ic,()->ic.invalidate(),1.08f);
  }
  View bellH=topBar.findViewWithTag("boubouBell");
  if(bellH!=null){
   bellH.setFocusable(true);bellH.setFocusableInTouchMode(false);
   bellH.setClickable(true);
   bellH.setOnClickListener(v->boubouDialog());
   focusFx(bellH,()->{},1.15f);
  }
  FrameLayout.LayoutParams tcp=new FrameLayout.LayoutParams(-2,-2);
  tcp.gravity=Gravity.TOP|Gravity.CENTER_HORIZONTAL;tcp.setMargins(dp(16),dp(6),dp(16),0);
  root.addView(topBar,tcp);
  stLastAt=0;
 }
 void stTap(int kind){
  if(kind==ST_VPN){
   String pkg=ensureVpnSelection(sp,vpnApps());
   if(!pkg.isEmpty())launchPkg(pkg);
   else Toast.makeText(this,"Δεν βρέθηκε εφαρμογή VPN",Toast.LENGTH_SHORT).show();
  }else if(kind==ST_UPD){
   String tag=sp.getString("upd_avail_tag",""),apk=sp.getString("upd_avail_apk","");
   String cur="";try{cur=getPackageManager().getPackageInfo(getPackageName(),0).versionName;}catch(Exception e){}
   if(!tag.isEmpty()&&!apk.isEmpty()){updDialogTag=tag;updRemindPending=false;showUpdateDialog(tag,cur,apk);}
   else{updAttemptAt=0;maybeUpdateCheck();
    Toast.makeText(this,"Έλεγχος για ενημέρωση…",Toast.LENGTH_SHORT).show();}
  }else openDeviceSettings();
 }
 List<String[]> vpnApps(){
  long now=System.currentTimeMillis();
  if(vpnAppsCache!=null&&now-vpnAppsAt<60000)return vpnAppsCache;
  vpnAppsCache=vpnAppsCtx(this);vpnAppsAt=now;return vpnAppsCache;
 }
 // v7.47: a VPN app declares a service for action
 // android.net.VpnService guarded by BIND_VPN_SERVICE; it does
 // NOT request that permission, so the v7.45/46 scan found
 // nothing and the icon never showed. Query the service action,
 // with a service-permission scan as fallback.
 static List<String[]> vpnAppsCtx(Context c){
  List<String[]> out=new ArrayList<>();
  try{
   PackageManager pm=c.getPackageManager();
   java.util.LinkedHashSet<String> pkgs=new java.util.LinkedHashSet<>();
   try{
    for(ResolveInfo ri:pm.queryIntentServices(
      new Intent("android.net.VpnService"),0)){
     if(ri.serviceInfo!=null)pkgs.add(ri.serviceInfo.packageName);
    }
   }catch(Exception e){}
   if(pkgs.isEmpty()){
    for(PackageInfo pi:pm.getInstalledPackages(PackageManager.GET_SERVICES)){
     if(pi.services==null)continue;
     for(ServiceInfo si:pi.services)
      if("android.permission.BIND_VPN_SERVICE".equals(si.permission)){
       pkgs.add(pi.packageName);break;}
    }
   }
   for(String pkg:pkgs){
    if(pkg.equals(c.getPackageName()))continue;
    String label=pkg;
    try{label=String.valueOf(pm.getApplicationLabel(
      pm.getApplicationInfo(pkg,0)));}catch(Exception e){}
    out.add(new String[]{pkg,label});
   }
  }catch(Exception e){}
  Collections.sort(out,(a,b)->a[1].compareToIgnoreCase(b[1]));
  return out;
 }
 // v7.47 auto-select (user 23/12): if no VPN app is selected,
 // or the selected one was uninstalled, pick the first
 // installed VPN app alphabetically by label, save it and mark
 // it automatic. A manual pick in Settings is respected while
 // that app stays installed. No app installed -> no icon.
 static String ensureVpnSelection(SharedPreferences p,List<String[]> apps){
  String pkg=p.getString("st_vpn_pkg","");
  boolean valid=false;
  for(String[] a:apps)if(a[0].equals(pkg)){valid=true;break;}
  if(valid)return pkg;
  if(apps.isEmpty()){
   if(!pkg.isEmpty())p.edit().putString("st_vpn_pkg","")
     .putBoolean("st_vpn_auto",true).apply();
   return "";
  }
  pkg=apps.get(0)[0];
  p.edit().putString("st_vpn_pkg",pkg)
    .putBoolean("st_vpn_auto",true).apply();
  return pkg;
 }
 boolean netState(int[] linkKind){return netStateCtx(this,linkKind);}
 static boolean netStateCtx(Context c,int[] linkKind){ // 0 none 1 wifi 2 ethernet 3 other
  linkKind[0]=0;
  try{
   ConnectivityManager cm=(ConnectivityManager)c.getSystemService(CONNECTIVITY_SERVICE);
   if(cm==null)return false;
   if(Build.VERSION.SDK_INT>=23){
    // v7.50 fix (user photo 23/12): when a VPN is active,
    // getActiveNetwork() IS the VPN (no Wi-Fi transport), so
    // reading only it left linkKind=0 and the Wi-Fi icon red
    // while Wi-Fi was connected. Scan ALL networks: the
    // underlying Wi-Fi/Ethernet link decides the link icon
    // (green when connected, red only when no such link),
    // any validated network decides the internet icon.
    boolean validated=false;
    for(Network nn:cm.getAllNetworks()){
     NetworkCapabilities cap=cm.getNetworkCapabilities(nn);
     if(cap==null)continue;
     if(cap.hasCapability(NetworkCapabilities.NET_CAPABILITY_INTERNET)
       &&cap.hasCapability(NetworkCapabilities.NET_CAPABILITY_VALIDATED))
      validated=true;
     if(cap.hasTransport(NetworkCapabilities.TRANSPORT_ETHERNET))
      linkKind[0]=2;
     else if(cap.hasTransport(NetworkCapabilities.TRANSPORT_WIFI)
       &&linkKind[0]!=2)
      linkKind[0]=1;
     else if(cap.hasTransport(NetworkCapabilities.TRANSPORT_CELLULAR)
       &&linkKind[0]==0)
      linkKind[0]=3;
    }
    return validated;
   }
   NetworkInfo ni=cm.getActiveNetworkInfo();
   if(ni!=null&&ni.isConnected()){
    linkKind[0]=ni.getType()==ConnectivityManager.TYPE_WIFI?1
      :ni.getType()==ConnectivityManager.TYPE_ETHERNET?2:3;
    return true;
   }
  }catch(Exception e){}
  return false;
 }
 static boolean btOn(){
  try{
   android.bluetooth.BluetoothAdapter a=
     android.bluetooth.BluetoothAdapter.getDefaultAdapter();
   return a!=null&&a.isEnabled();
  }catch(Exception e){return false;}
 }
 static boolean btExists(){
  try{return android.bluetooth.BluetoothAdapter.getDefaultAdapter()!=null;}
  catch(Exception e){return false;}
 }
 static boolean usbMountedCtx(Context c){
  try{
   if(Build.VERSION.SDK_INT>=24){
    android.os.storage.StorageManager sm=
      (android.os.storage.StorageManager)c.getSystemService(STORAGE_SERVICE);
    if(sm!=null)for(android.os.storage.StorageVolume v:sm.getStorageVolumes()){
     if(v.isRemovable()&&android.os.Environment.MEDIA_MOUNTED.equals(v.getState()))
      return true;
    }
    return false;
   }
  }catch(Exception e){}
  return false;
 }
 static boolean storageLowCtx(Context c){
  try{
   android.os.StatFs sf=new android.os.StatFs(
     android.os.Environment.getDataDirectory().getPath());
   long free=sf.getAvailableBytes(),total=sf.getTotalBytes();
   return total>0&&(free<500L*1024*1024||free*10<total);
  }catch(Exception e){return false;}
 }
 void updateTopBar(Date now){
  if(topBar==null||topClock==null)return;
  long ms=System.currentTimeMillis();
  boolean iconsToo=ms-stLastAt>=4000||stLastAt==0;
  if(iconsToo)stLastAt=ms;
  refreshStatusPill(this,sp,topClock,stIcons,topBar,vpnApps(),iconsToo);
 }
 void topBarDialog(){
  String[] items=new String[11];
  items[0]=(sp.getBoolean("clockoverlay",true)?"✓ ":"○ ")+"Μικρό ρολόι πάνω: ON/OFF";
  items[1]="🕐 Μορφή ρολογιού: "+(sp.getBoolean("clk12",false)?"12ωρο":"24ωρο")
    +(sp.getBoolean("clksec",false)?" · με δευτερόλεπτα":"")
    +(sp.getBoolean("clkdate",false)?" · με ημερομηνία":"")
    +" · "+(sp.getInt("clksize",0)==1?"μεγαλύτερο":sp.getInt("clksize",0)==2?"μικρότερο":"μικρό");
  for(int k=0;k<7;k++)
   items[2+k]=(stOn(k)?"✓ ":"○ ")+"Εικονίδιο: "+stNames[k];
  List<String[]> vapps=vpnApps();
  String pkg=ensureVpnSelection(sp,vapps);
  String vpnLabel=vapps.isEmpty()?"καμία εφαρμογή VPN εγκατεστημένη":"Αυτόματα";
  for(String[] a:vapps)if(a[0].equals(pkg))
   vpnLabel=a[1]+(sp.getBoolean("st_vpn_auto",true)?" (αυτόματα)":"");
  items[9]="🛡 Εφαρμογή VPN που παρακολουθείται: "+vpnLabel;
  items[10]="ℹ Πράσινο = ενεργό · Κόκκινο = ανενεργό";
  showList("Ρολόι & εικονίδια πάνω",items,w->{
   if(w==0){sp.edit().putBoolean("clockoverlay",
     !sp.getBoolean("clockoverlay",true)).apply();}
   else if(w==1){clockDialog();return;}
   else if(w>=2&&w<=8){
    int k=w-2;sp.edit().putBoolean(stKeys[k],!stOn(k)).apply();
   }else if(w==9){vpnPickDialog();return;}
   else{
    showText("Εικονίδια πάνω",
     "Μικρά εικονίδια χωρίς γράμματα, πάνω στη μέση δίπλα στο ρολόι.\n\n"
     +"• Πράσινο: ενεργό. Κόκκινο: ανενεργό.\n"
     +"• Το εικονίδιο VPN φαίνεται μόνο αν υπάρχει εγκατεστημένη εφαρμογή VPN. "
     +"Αν υπάρχουν περισσότερες από μία, το Android δεν λέει σίγουρα ποια είναι ενεργή, "
     +"γι' αυτό επιλέγεται αυτόματα η πρώτη αλφαβητικά και μπορείτε να την αλλάξετε από εδώ· το πράσινο σημαίνει ότι υπάρχει ενεργή σύνδεση VPN.\n"
     +"• Πατώντας ένα εικονίδιο με το τηλεχειριστήριο ανοίγει η αντίστοιχη εφαρμογή ή ρύθμιση.\n"
     +"• Η ενημέρωση φαίνεται μόνο όταν υπάρχει νέα έκδοση και ο χώρος μόνο όταν γεμίζει.");
    return;
   }
   stLastAt=0;updateTopBar(new Date());topBarDialog();
  });
 }
 void clockDialog(){
  String[] items={
   (sp.getBoolean("clk12",false)?"○ ":"✓ ")+"24ωρο",
   (sp.getBoolean("clk12",false)?"✓ ":"○ ")+"12ωρο",
   (sp.getBoolean("clksec",false)?"✓ ":"○ ")+"Δευτερόλεπτα",
   (sp.getBoolean("clkdate",false)?"✓ ":"○ ")+"Ημερομηνία",
   (sp.getInt("clksize",0)==2?"✓ ":"○ ")+"Μέγεθος: μικρότερο",
   (sp.getInt("clksize",0)==0?"✓ ":"○ ")+"Μέγεθος: μικρό",
   (sp.getInt("clksize",0)==1?"✓ ":"○ ")+"Μέγεθος: μεγαλύτερο"};
  showList("Μικρό ρολόι",items,w->{
   if(w==0)sp.edit().putBoolean("clk12",false).apply();
   else if(w==1)sp.edit().putBoolean("clk12",true).apply();
   else if(w==2)sp.edit().putBoolean("clksec",!sp.getBoolean("clksec",false)).apply();
   else if(w==3)sp.edit().putBoolean("clkdate",!sp.getBoolean("clkdate",false)).apply();
   else sp.edit().putInt("clksize",w==4?2:w==5?0:1).apply();
   updateTopBar(new Date());clockDialog();
  });
 }
 void vpnPickDialog(){
  List<String[]> apps=vpnApps();
  String cur=ensureVpnSelection(sp,apps);
  boolean auto=sp.getBoolean("st_vpn_auto",true);
  String[] items=new String[apps.size()+1];
  items[0]=(auto?"✓ ":"○ ")
    +"Αυτόματα (πρώτη εφαρμογή VPN αλφαβητικά)";
  for(int i=0;i<apps.size();i++)
   items[i+1]=(!auto&&apps.get(i)[0].equals(cur)?"✓ ":"○ ")
     +apps.get(i)[1];
  if(apps.isEmpty()){
   showText("Εφαρμογή VPN","Δεν βρέθηκε εγκατεστημένη εφαρμογή VPN σε αυτή τη συσκευή. "
    +"Το εικονίδιο VPN θα εμφανιστεί μόνο όταν εγκατασταθεί κάποια.");
   return;
  }
  showList("Εφαρμογή VPN",items,w->{
   if(w==0){sp.edit().putString("st_vpn_pkg","")
     .putBoolean("st_vpn_auto",true).apply();
    ensureVpnSelection(sp,apps);}
   else sp.edit().putString("st_vpn_pkg",apps.get(w-1)[0])
     .putBoolean("st_vpn_auto",false).apply();
   stLastAt=0;updateTopBar(new Date());topBarDialog();
  });
 }
 // Drawn status glyphs - no font/emoji dependence on the TV box.
 static class StatusIcon extends View{
  int kind,linkKind=0;boolean active=false;
  StatusIcon(Context c,int k){super(c);kind=k;}
  protected void onDraw(Canvas cv){
   super.onDraw(cv);
   float w=getWidth(),h=getHeight(),cx=w/2f,cy=h/2f,u=Math.min(w,h)/30f;
   int col=active?Color.rgb(74,222,128):Color.rgb(248,113,113);
   Paint p=new Paint(Paint.ANTI_ALIAS_FLAG);
   p.setStyle(Paint.Style.STROKE);p.setStrokeWidth(2.9f*u);
   p.setStrokeCap(Paint.Cap.ROUND);p.setStrokeJoin(Paint.Join.ROUND);
   p.setColor(col);
   p.setShadowLayer(3f*u,0,1f*u,Color.argb(190,0,0,0));
   if(isFocused()){
    Paint ring=new Paint(Paint.ANTI_ALIAS_FLAG);
    ring.setStyle(Paint.Style.STROKE);ring.setStrokeWidth(2.2f*u);
    ring.setColor(Color.WHITE);
    cv.drawRoundRect(1.5f*u,1.5f*u,w-1.5f*u,h-1.5f*u,8*u,8*u,ring);
   }
   Path path=new Path();
   if(kind==ST_VPN){ // shield + check
    path.moveTo(cx,cy-10*u);path.lineTo(cx+8*u,cy-7*u);
    path.lineTo(cx+8*u,cy+1*u);
    path.quadTo(cx+8*u,cy+8*u,cx,cy+11*u);
    path.quadTo(cx-8*u,cy+8*u,cx-8*u,cy+1*u);
    path.lineTo(cx-8*u,cy-7*u);path.close();
    cv.drawPath(path,p);
    path.reset();path.moveTo(cx-4*u,cy);path.lineTo(cx-1*u,cy+3.5f*u);
    path.lineTo(cx+4.5f*u,cy-3.5f*u);cv.drawPath(path,p);
   }else if(kind==ST_NET){ // globe
    cv.drawCircle(cx,cy,9.5f*u,p);
    cv.drawLine(cx-9.5f*u,cy,cx+9.5f*u,cy,p);
    RectF oval=new RectF(cx-4.5f*u,cy-9.5f*u,cx+4.5f*u,cy+9.5f*u);
    cv.drawOval(oval,p);
   }else if(kind==ST_LINK&&linkKind==2){ // ethernet plug
    cv.drawRoundRect(cx-7*u,cy-6*u,cx+7*u,cy+5*u,2*u,2*u,p);
    for(int i=-1;i<=1;i++)cv.drawLine(cx+i*4*u,cy-6*u,cx+i*4*u,cy-10*u,p);
    cv.drawLine(cx,cy+5*u,cx,cy+10*u,p);
   }else if(kind==ST_LINK){ // wifi: upright arcs opening UP over dot
    float dy=cy+8*u;
    for(int i=0;i<3;i++){
     float r=(5f+i*4.2f)*u;
     RectF arc=new RectF(cx-r,dy-r,cx+r,dy+r);
     cv.drawArc(arc,225,90,false,p); // top quarter only, symmetric
    }
    Paint dot=new Paint(Paint.ANTI_ALIAS_FLAG);dot.setColor(col);
    dot.setShadowLayer(3f*u,0,1f*u,Color.argb(190,0,0,0));
    cv.drawCircle(cx,dy,2.2f*u,dot);
   }else if(kind==ST_BT){ // bluetooth rune
    path.moveTo(cx-5*u,cy-6*u);path.lineTo(cx+5*u,cy+4*u);
    path.lineTo(cx,cy+9*u);path.lineTo(cx,cy-9*u);
    path.lineTo(cx+5*u,cy-4*u);path.lineTo(cx-5*u,cy+6*u);
    cv.drawPath(path,p);
   }else if(kind==ST_USB){ // usb trident
    cv.drawLine(cx,cy+10*u,cx,cy-4*u,p);
    path.moveTo(cx,cy+2*u);path.lineTo(cx-7*u,cy-3*u);path.lineTo(cx-7*u,cy-8*u);
    cv.drawPath(path,p);path.reset();
    path.moveTo(cx,cy+5*u);path.lineTo(cx+7*u,cy);path.lineTo(cx+7*u,cy-5*u);
    cv.drawPath(path,p);
    Paint dot=new Paint(Paint.ANTI_ALIAS_FLAG);dot.setColor(col);
    cv.drawCircle(cx-7*u,cy-9.5f*u,2.2f*u,dot);
    cv.drawRect(cx+5*u,cy-9*u,cx+9*u,cy-5*u,p);
    path.reset();path.moveTo(cx-3*u,cy-10*u);path.lineTo(cx,cy-6*u);
    path.lineTo(cx+3*u,cy-10*u);cv.drawPath(path,p);
   }else if(kind==ST_UPD){ // download arrow into tray
    cv.drawLine(cx,cy-10*u,cx,cy+3*u,p);
    path.moveTo(cx-5*u,cy-2*u);path.lineTo(cx,cy+4*u);path.lineTo(cx+5*u,cy-2*u);
    cv.drawPath(path,p);path.reset();
    path.moveTo(cx-9*u,cy+6*u);path.lineTo(cx-9*u,cy+10*u);
    path.lineTo(cx+9*u,cy+10*u);path.lineTo(cx+9*u,cy+6*u);
    cv.drawPath(path,p);
   }else{ // storage cylinder
    cv.drawOval(new RectF(cx-8*u,cy-10*u,cx+8*u,cy-4*u),p);
    path.moveTo(cx-8*u,cy-7*u);path.lineTo(cx-8*u,cy+7*u);
    path.quadTo(cx,cy+12*u,cx+8*u,cy+7*u);path.lineTo(cx+8*u,cy-7*u);
    cv.drawPath(path,p);
    cv.drawArc(new RectF(cx-8*u,cy-3*u,cx+8*u,cy+3*u),0,180,false,p);
   }
  }
 }
 // Serves the downloaded update APK to the Android installer.
 public static class UpdateProvider extends ContentProvider{
  public boolean onCreate(){return true;}
  public Cursor query(Uri u,String[] pr,String s,String[] sa,String so){return null;}
  public String getType(Uri u){return "application/vnd.android.package-archive";}
  public Uri insert(Uri u,ContentValues v){return null;}
  public int delete(Uri u,String s,String[] sa){return 0;}
  public int update(Uri u,ContentValues v,String s,String[] sa){return 0;}
  public ParcelFileDescriptor openFile(Uri u,String mode)
      throws java.io.FileNotFoundException{
   java.io.File dir=getContext().getExternalFilesDir(null);
   if(dir==null)dir=getContext().getCacheDir();
   java.io.File f=new java.io.File(dir,"greek-tv-launcher-update.apk");
   return ParcelFileDescriptor.open(f,ParcelFileDescriptor.MODE_READ_ONLY);
  }
 }

 String[] settingsItems(){
  String[] items={(isDefaultHome()?"🏠 Αρχική οθόνη: Εγώ ✓":"🏠 Κάνε με αρχική οθόνη"),"⚙ Ρυθμίσεις συσκευής (Android TV)","Περιοχή καιρού: "+weatherPlaceLabel(),"Αγαπημένη ομάδα: "+team(),"Άθλημα: "+sport(),
   "🎨 Θέμα: "+wallNames[themeIdx()],"🖼 Φόντο: "+wallNames[wallIdx()],"✨ Χρώμα έμφασης: "+accentNames[accentIdx()],
   "Προσθήκη εφαρμογής στη μπάρα","Αφαίρεση από τη μπάρα","Επαναφορά μπάρας",
   "Προσθήκη widget","Επαναφορά widgets",(notifAccessEnabled()?"✉ Email/Gmail ειδοποιήσεις: Ενεργό ✓":"✉ Email/Gmail ειδοποιήσεις: Ενεργοποίηση"),"Σύνδεση Google","Αποσύνδεση Google","Ανανέωση ειδήσεων / μεταδόσεων / καιρού / σκορ","⏰ Υπενθυμίσεις",(sp.getBoolean("library66",true)?"🎬 Βιβλιοθήκη ταινιών/σειρών: ON ✓":"🎬 Βιβλιοθήκη ταινιών/σειρών: OFF"),(sp.getBoolean("radio66",false)?"📻 Ράδιο player: ON ✓":"📻 Ράδιο player: OFF"),(sp.getBoolean("goalalerts",false)?"⚽ Ειδοποιήσεις γκολ/περιόδου/τελικού: ON ✓":"⚽ Ειδοποιήσεις γκολ/περιόδου/τελικού: OFF"),"📌 Επαναφορά καρφωμένων σταθμών",(sp.getString("simkl_token","").isEmpty()?"🎬 Simkl: Σύνδεση (προαιρετικό)":"🎬 Simkl: Συνδεδεμένο ✓"),"🛰 Προφύλαξη δορυφόρου: "+saverLabel(),"📺 Πρόγραμμα TV — πάροχος: "+tgProviderLabel(),"🕐 Ρολόι & εικονίδια πάνω",(sp.getBoolean("boubou_on",false)?"🔔 Ρύθμιση Muse: ON ✓":"🔔 Ρύθμιση Muse: OFF"),(sp.getBoolean("holiday_sound",true)?"🔔 Ήχος εορταστικού θέματος: ON ✓":"🔔 Ήχος εορταστικού θέματος: OFF"),"💬 Πες μας τη γνώμη σου","🎨 Βάλε και θέμα της ομάδας μου","📖 Οδηγός χρήσης (κινητό)","🏠 Μεγάλο παράθυρο αριστερά: "+addonName(bigAddon()),"🏠 Μικρό παράθυρο δεξιά: "+addonName(smallAddon()),"📺 Σήματα καναλιών: "+(sp.getBoolean("logo_dark",true)?"Σκοτεινά":"Ανοιχτά")};
  return items;
 }
 void settingsAction(int w){

   if(w==0)requestHome();
   else if(w==1)openDeviceSettings();
   else if(w==2){String[] n=new String[cities.length+1];n[0]="📍 Αυτόματη περιοχή (GPS / ίντερνετ)";for(int i=0;i<cities.length;i++)n[i+1]=cities[i][0];
    showListSized("Περιοχή καιρού",n,0,16,ww->{
     if(ww==0){sp.edit().putBoolean("weatherAuto",true).apply();
      if(Build.VERSION.SDK_INT>=23)requestPermissions(new String[]{"android.permission.ACCESS_COARSE_LOCATION","android.permission.ACCESS_FINE_LOCATION"},43);}
     else sp.edit().putBoolean("weatherAuto",false).putInt("city",ww-1).apply();
     build();tickOnce();loadAll();});}
   else if(w==3)choose("Αγαπημένη ομάδα",teams,"team");
   else if(w==4)choose("Άθλημα",sports,"sport");
   else if(w==5)chooseWallGrouped(true);
   else if(w==6)chooseWallGrouped(false);
   else if(w==7)showList("Χρώμα έμφασης",marked(accentNames,accentIdx()),ww->applyAccent(ww));
   else if(w==8)addToDockDialog();
   else if(w==9)removeFromDockDialog();
   else if(w==10){appsCache=null;sp.edit().remove("dock").remove("dockver").apply();moveId=null;renderDock(0);Toast.makeText(this,"Η μπάρα επανήλθε",Toast.LENGTH_SHORT).show();}
   else if(w==11)addWidgetDialog();
   else if(w==12){sp.edit().remove("widgetorder").apply();moveWidgetId=null;renderWidgets(null,false);Toast.makeText(this,"Τα widgets επανήλθαν",Toast.LENGTH_SHORT).show();}
   else if(w==13)openNotifAccess();
   else if(w==14)connectGoogle();
   else if(w==15){sp.edit().remove("gaccount").apply();loadAll();}
   else if(w==16){lastBcFetch=0;loadAll();}
   else if(w==17)showReminders();
   else if(w==18){boolean on=!sp.getBoolean("library66",true);sp.edit().putBoolean("library66",on).apply();
    if(on){List<String> o=loadWidgetOrder();if(!o.contains("library")){o.add("library");saveWidgetOrder(o);}}
    Toast.makeText(this,on?"🎬 Βιβλιοθήκη: ON":"🎬 Βιβλιοθήκη: OFF",Toast.LENGTH_SHORT).show();build();tickOnce();loadAll();}
   else if(w==19){boolean on=!sp.getBoolean("radio66",false);sp.edit().putBoolean("radio66",on).apply();
    if(!on)stopRadio();
    Toast.makeText(this,on?"📻 Ράδιο: ON":"📻 Ράδιο: OFF",Toast.LENGTH_SHORT).show();build();tickOnce();loadAll();}
   else if(w==20)goalAlertsDialog();
   else if(w==21)restorePinnedStations();
   else if(w==22)showSimkl();
   else if(w==24)tgGroupsDialog(0);
   else if(w==25)topBarDialog();
   else if(w==26)boubouDialog();
   else if(w==27){boolean on=!sp.getBoolean("holiday_sound",true);sp.edit().putBoolean("holiday_sound",on).apply();
    Toast.makeText(this,on?"🔔 Ήχος εορταστικού θέματος: ON":"🔔 Ήχος εορταστικού θέματος: OFF",Toast.LENGTH_SHORT).show();
    if(on)playHolidaySound(wallIdx()>=18?wallIdx():18);}
   else if(w==28)feedbackDialog();
   else if(w==29)applyTeamTheme();
   else if(w==30)guideDialog();
   else if(w==31)chooseHomeAddon(true);
   else if(w==32)chooseHomeAddon(false);
   else if(w==33){boolean dk=sp.getBoolean("logo_dark",true);
    showList("📺 Σήματα καναλιών",new String[]{(dk?"✓ ":"")+"🌙 Σκοτεινά (ήπια, όνομα καναλιού)",(!dk?"✓ ":"")+"☀ Ανοιχτά (σήμα καναλιού)"},
     ww->{sp.edit().putBoolean("logo_dark",ww==0).apply();updateBcPanel();
      Toast.makeText(this,ww==0?"Σήματα καναλιών: σκοτεινά":"Σήματα καναλιών: ανοιχτά",Toast.LENGTH_SHORT).show();});}
   else saverDialog();
 }
 void settingsSection(String title,String subtitle,int[] idx){
  String[] all=settingsItems();
  String[] items=new String[idx.length+1];
  items[0]="↩ Επιστροφή";
  for(int i=0;i<idx.length;i++)items[i+1]=all[idx[i]];
  showListPretty(title,subtitle,items,w->{if(w==0)settingsDialog();else settingsAction(idx[w-1]);});
 }
 void settingsDialog(){
  String[] sections={
   "↩ Επιστροφή",
   "🎨 Εμφάνιση",
   "🏠 Αρχική οθόνη & μπάρα",
   "📺 Πρόγραμμα TV & αθλητικά",
   "📻 Ράδιο & βιβλιοθήκη",
   (sp.getBoolean("boubou_on",false)?"🔔 Ρύθμιση Muse: ON ✓":"🔔 Ρύθμιση Muse: OFF")
    +" · "+boubouName(sp),
   "☁ Λογαριασμοί & email",
   "⚙ Σύστημα & ενημέρωση"};
  showListPretty("⚙ Ρυθμίσεις","ΕΝΟΤΗΤΕΣ · ΕΠΙΛΟΓΗ ΜΕ ΤΗΛΕΧΕΙΡΙΣΤΗΡΙΟ",sections,w->{
   if(w==0){/* Επιστροφή: dialog already closed */}
   else if(w==1)settingsSection("🎨 Εμφάνιση","ΘΕΜΑ · ΦΟΝΤΟ · ΣΗΜΑΤΑ ΚΑΝΑΛΙΩΝ · ΗΧΟΣ · ΡΟΛΟΪ",
    new int[]{5,6,7,33,29,27,25,2,23});
   else if(w==2)settingsSection("🏠 Αρχική οθόνη & μπάρα","ΑΡΧΙΚΗ · ΕΦΑΡΜΟΓΕΣ ΜΠΑΡΑΣ · WIDGETS",
    new int[]{0,31,32,33,8,9,10,11,12});
   else if(w==3)settingsSection("📺 Πρόγραμμα TV & αθλητικά","ΚΑΝΑΛΙΑ · ΟΜΑΔΑ · ΕΙΔΟΠΟΙΗΣΕΙΣ · ΥΠΕΝΘΥΜΙΣΕΙΣ",
    new int[]{24,3,29,4,20,17});
   else if(w==4)settingsSection("📻 Ράδιο & βιβλιοθήκη","ΡΑΔΙΟ · ΣΤΑΘΜΟΙ · ΤΑΙΝΙΕΣ/ΣΕΙΡΕΣ · SIMKL",
    new int[]{19,21,18,22});
   else if(w==5)boubouDialog();
   else if(w==6)settingsSection("☁ Λογαριασμοί & email","EMAIL · GOOGLE",
    new int[]{13,14,15});
   else settingsSection("⚙ Σύστημα & ενημέρωση","ΣΥΣΚΕΥΗ · ΑΝΑΝΕΩΣΗ · ΟΔΗΓΟΣ · ΓΝΩΜΗ",
    new int[]{1,16,30,28});
  });
 }
 void choose(String title,String[] vals,String key){showList(title,vals,w->{sp.edit().putString(key,vals[w]).apply();if(key.equals("team")||key.equals("sport")){scoreList=new ArrayList<>();fullScores="Φόρτωση…";if(wScore!=null)wScore.setText("Φόρτωση…");lastBcFetch=0;}loadAll();
  if(key.equals("team")){
   String[] tn={"Παναθηναϊκός","Ολυμπιακός","ΑΕΚ","ΠΑΟΚ","Άρης","Ηρακλής"};
   int k=-1;for(int i=0;i<tn.length;i++)if(tn[i].equals(vals[w]))k=i;
   if(k>=0){final int fk=k;
    showList("Θέλεις και θέμα ομάδας;",new String[]{"☀ Ανοιχτό","🌙 Σκούρο","Όχι τώρα"},
     ww->{if(ww<2)applyTheme(22+fk*2+ww);});
   }
  }});}

 static boolean vpnActiveCtx(Context ctx){
  try{
   ConnectivityManager cm=(ConnectivityManager)ctx.getSystemService(Context.CONNECTIVITY_SERVICE);
   if(cm==null)return false;
   if(Build.VERSION.SDK_INT>=23){
    Network[] nets=cm.getAllNetworks();
    if(nets!=null)for(Network n:nets){
     NetworkCapabilities cap=cm.getNetworkCapabilities(n);
     if(cap!=null&&cap.hasTransport(NetworkCapabilities.TRANSPORT_VPN))return true;
     try{android.net.LinkProperties lpr=cm.getLinkProperties(n);
      String ifn=lpr!=null?lpr.getInterfaceName():null;
      if(ifn!=null&&(ifn.startsWith("tun")||ifn.startsWith("ppp")))return true;
     }catch(Exception e){}
    }
   }
   NetworkInfo ni=cm.getActiveNetworkInfo();
   return ni!=null&&ni.getType()==ConnectivityManager.TYPE_VPN;
  }catch(Exception e){return false;}
 }
 void tickOnce(){if(clock==null)return;Date now=new Date();
  clock.setText(new SimpleDateFormat("HH:mm",new Locale("el","GR")).format(now));
  updateTopBar(now);
  if(clockSec!=null)clockSec.setText(new SimpleDateFormat("ss",new Locale("el","GR")).format(now));
  String date=new SimpleDateFormat("EEEE d MMMM",new Locale("el","GR")).format(now);
  topLine.setText(date);
  if(clockWeather!=null)clockWeather.setText(sp.getString("clockweather","☁ --°"));
  if(wMem!=null)wMem.setText(memText());
  if(radioSleepBtn!=null)radioSleepBtn.setText(sleepLabel());}
 int tickCount=0;boolean liveRefreshing=false;
 void tick(){Handler h=new Handler(Looper.getMainLooper());Runnable r=new Runnable(){public void run(){tickOnce();
   // v4.7: refresh live score/minute on the right panel each minute
   if(++tickCount%60==0)refreshLive();
   h.postDelayed(this,1000);}};r.run();}
 int bcRefreshTick=0;
 boolean bcCacheable(String bc){return bc!=null&&!bc.trim().isEmpty()&&!bc.startsWith("Μεταδόσεις μη")&&!bc.startsWith("Η πηγή")&&!bc.startsWith("Δεν υπάρχουν")&&!bc.startsWith("Κανένας αγώνας")&&!bc.startsWith("Φόρτωση");}
 void refreshLive(){
  if(liveRefreshing)return;liveRefreshing=true;
  final boolean doBc=(++bcRefreshTick%7==0)||!bcCacheable(fullBroadcasts); // v7.63: retry every minute until a good list exists, then every ~7 min
  new Thread(()->{try{
   String sc=scoresText();String bc;
   if(doBc)bc=broadcastsText();
   else{
    bc=fullBroadcasts;
    // v7.61: minute+score every minute from matches API,
    // programme itself only every ~7 min
    try{
     if(bcList!=null&&!bcList.isEmpty()){
      long now3=System.currentTimeMillis();boolean any=false;
      for(BcItem it:bcList)if(it.start<=now3&&it.start>now3-4L*3600*1000)any=true;
      if(any){
       attachLiveScores(bcList);
       StringBuilder nb=new StringBuilder();
       for(BcItem it:bcList){if(nb.length()>0)nb.append("\n");nb.append(bcLine(it));}
       bc=nb.toString();
      }
     }
    }catch(Exception e){}
   }
   fullScores=sc;fullBroadcasts=bc;
   bcSaveGood(bc);
   runOnUiThread(()->{
    if(wScore!=null)wScore.setText(bcColored(firstLines(sc,3)));
    updateBcPanel();});
  }catch(Exception e){}finally{liveRefreshing=false;}}).start();
 }
 void loadAll(){loadLibrary();loadStations();
  // v7.63: broadcasts FIRST in their own thread - slow weather/
  // news feeds must never delay or starve the programme panel.
  new Thread(()->{String bc=broadcastsText();fullBroadcasts=bc;bcSaveGood(bc);
   runOnUiThread(()->updateBcPanel());}).start();
  new Thread(()->{String w=weatherText(),n=newsText(),sc=scoresText(),g=googleText(),sn=sportNewsText();
  fullWeather=w;fullNews=n;fullScores=sc;fullGoogle=g;fullSportNews=sn;
  runOnUiThread(()->{
   if(wWeather!=null)wWeather.setText(firstLines(w,2));
   if(wNews!=null)wNews.setText(firstLines(n,2));
   if(wScore!=null)wScore.setText(bcColored(firstLines(sc,3)));
   if(wSportNews!=null)wSportNews.setText(firstLines(sn,2));
   if(wCal!=null)wCal.setText(firstLines(g,3));
   updateBcPanel();
   tickOnce();});}).start();}
 String firstLines(String s,int max){String[] a=s.split("\n");StringBuilder o=new StringBuilder();for(int i=0;i<Math.min(max,a.length);i++){if(i>0)o.append("\n");o.append(a[i]);}return o.toString();}
 String fetch(String u){try{HttpURLConnection c=(HttpURLConnection)new URL(u).openConnection();c.setConnectTimeout(8000);c.setReadTimeout(8000);c.setRequestProperty("User-Agent",GN_UA);c.setRequestProperty("Accept","application/rss+xml,application/xml,text/xml,text/html,*/*");c.setRequestProperty("Accept-Language","el-GR,el;q=0.9");BufferedReader br=new BufferedReader(new InputStreamReader(c.getInputStream(),"UTF-8"));StringBuilder sb=new StringBuilder();String l;while((l=br.readLine())!=null&&sb.length()<3000000)sb.append(l).append('\n');return sb.toString();}catch(Exception e){return "";}}
 String weatherPlaceLabel(){
  if(sp.getBoolean("weatherAuto",true)){
   String n=sp.getString("autoPlace","");
   return n.isEmpty()?"Αυτόματη":"Αυτόματη ("+n+")";
  }
  return cityName();
 }
 String weatherIcon(int code,boolean isDay){
  if(code==0)return isDay?"☀":"🌙";
  if(code==1||code==2)return isDay?"🌤":"☁";
  if(code==3)return "☁";
  if(code==45||code==48)return "🌫";
  if(code>=51&&code<=57)return "🌦";
  if(code>=61&&code<=67)return "🌧";
  if(code>=71&&code<=77)return "❄";
  if(code>=80&&code<=82)return "🌦";
  if(code>=85&&code<=86)return "🌨";
  if(code>=95)return "⛈";
  return "☁";
 }
 String weatherCond(int code){
  if(code==0)return "Καθαρός";
  if(code==1)return "Σχεδόν καθαρός";
  if(code==2)return "Λίγη συννεφιά";
  if(code==3)return "Συννεφιά";
  if(code==45||code==48)return "Ομίχλη";
  if(code>=51&&code<=57)return "Ψιλόβροχο";
  if(code>=61&&code<=67)return "Βροχή";
  if(code>=71&&code<=77)return "Χιόνι";
  if(code>=80&&code<=82)return "Μπόρες";
  if(code>=85&&code<=86)return "Χιονομπόρες";
  if(code>=95)return "Καταιγίδα";
  return "—";
 }
 String reversePlace(double lat,double lon){
  try{
   String j=fetch("https://api.bigdatacloud.net/data/reverse-geocode-client?latitude="+lat+"&longitude="+lon+"&localityLanguage=el");
   JSONObject o=new JSONObject(j);
   String city=o.optString("city","");String loc=o.optString("locality","");String sub=o.optString("principalSubdivision","");
   if(!loc.isEmpty()&&!loc.equals(city))return loc+(city.isEmpty()?"":", "+city);
   if(!city.isEmpty())return city;
   if(!loc.isEmpty())return loc;
   if(!sub.isEmpty())return sub;
  }catch(Exception e){}
  return "";
 }
 // returns {name,lat,lon,source}
 String[] resolveWeatherPlace(){
  int i=Math.max(0,Math.min(cities.length-1,sp.getInt("city",0)));
  if(!sp.getBoolean("weatherAuto",true))return new String[]{cities[i][0],cities[i][1],cities[i][2],"επιλεγμένη πόλη"};
  // 1) Device location (GPS/network last known), if permission granted
  try{
   LocationManager lm=(LocationManager)getSystemService(LOCATION_SERVICE);
   Location best=null;
   if(lm!=null){
    for(String prov:lm.getProviders(true)){
     try{Location l=lm.getLastKnownLocation(prov);
      if(l!=null&&(best==null||l.getTime()>best.getTime()))best=l;
     }catch(SecurityException se){}catch(Exception e){}
    }
   }
   if(best!=null){
    double lat=best.getLatitude(),lon=best.getLongitude();
    String name=reversePlace(lat,lon);
    if(name.isEmpty())name=sp.getString("autoPlace","Η περιοχή σας");
    sp.edit().putString("autoPlace",name).apply();
    return new String[]{name,""+lat,""+lon,"τοποθεσία συσκευής"};
   }
  }catch(Exception e){}
  // 2) IP geolocation from the internet connection
  try{
   String j=fetch("https://ipwho.is/?fields=success,city,region,latitude,longitude");
   JSONObject o=new JSONObject(j);
   if(o.optBoolean("success",true)&&o.has("latitude")&&o.has("longitude")){
    double lat=o.getDouble("latitude"),lon=o.getDouble("longitude");
    String name=reversePlace(lat,lon);
    if(name.isEmpty()){
     name=o.optString("city","");
     String region=o.optString("region","");
     if(!region.isEmpty()&&!region.equals(name))name=name.isEmpty()?region:name+", "+region;
    }
    if(name.isEmpty())name="Η περιοχή σας";
    sp.edit().putString("autoPlace",name).apply();
    return new String[]{name,""+lat,""+lon,"αυτόματα από ίντερνετ"};
   }
  }catch(Exception e){}
  // 3) Cached auto place, else manual city
  String cached=sp.getString("autoPlace","");
  if(!cached.isEmpty())return new String[]{cached,cities[i][1],cities[i][2],"αυτόματη (τελευταία γνωστή)"};
  return new String[]{cities[i][0],cities[i][1],cities[i][2],"επιλεγμένη πόλη"};
 }
 String fmt1(double v){return String.format(Locale.US,"%.1f",v).replace(".",",");}
 String windDir(double deg){
  String[] d={"Β","ΒΑ","Α","ΝΑ","Ν","ΝΔ","Δ","ΒΔ"};
  return d[(int)Math.round(((deg%360)+360)%360/45.0)%8];
 }
 String weatherText(){
  String[] place=resolveWeatherPlace();
  String url="https://api.open-meteo.com/v1/forecast?latitude="+place[1]+"&longitude="+place[2]
   +"&current=temperature_2m,relative_humidity_2m,apparent_temperature,is_day,precipitation,weather_code,cloud_cover,pressure_msl,wind_speed_10m,wind_direction_10m,wind_gusts_10m"
   +"&hourly=temperature_2m,weather_code,precipitation_probability,precipitation,wind_speed_10m"
   +"&daily=weather_code,temperature_2m_max,temperature_2m_min,sunrise,sunset,precipitation_sum,precipitation_probability_max,wind_speed_10m_max,uv_index_max"
   +"&timezone=Europe%2FAthens&forecast_days=7";
  String j=fetch(url);
  try{
   JSONObject o=new JSONObject(j);JSONObject cur=o.getJSONObject("current");JSONObject d=o.getJSONObject("daily");JSONObject h=o.getJSONObject("hourly");
   int code=cur.getInt("weather_code");boolean isDay=cur.optInt("is_day",1)==1;
   String icon=weatherIcon(code,isDay);String cond=weatherCond(code);
   double temp=cur.getDouble("temperature_2m");
   sp.edit().putString("clockweather",icon+" "+Math.round(temp)+"°").apply();
   StringBuilder out=new StringBuilder();
   out.append(place[0]).append("  ").append(icon).append(" ").append(fmt1(temp)).append("°C · ").append(cond).append("\n");
   out.append("Σήμερα ").append(fmt1(d.getJSONArray("temperature_2m_min").getDouble(0))).append("–")
      .append(fmt1(d.getJSONArray("temperature_2m_max").getDouble(0))).append("°C · αισθητή ")
      .append(fmt1(cur.optDouble("apparent_temperature",temp))).append("°C · υγρασία ")
      .append(cur.optInt("relative_humidity_2m",0)).append("%\n");
   out.append("Άνεμος ").append(windDir(cur.optDouble("wind_direction_10m",0))).append(" ")
      .append(fmt1(cur.optDouble("wind_speed_10m",0))).append(" km/h (ριπές ")
      .append(fmt1(cur.optDouble("wind_gusts_10m",0))).append(") · συννεφιά ")
      .append(cur.optInt("cloud_cover",0)).append("% · πίεση ")
      .append(Math.round(cur.optDouble("pressure_msl",0))).append(" hPa\n");
   out.append("Βροχή τώρα ").append(fmt1(cur.optDouble("precipitation",0))).append(" mm · πιθανότητα σήμερα ")
      .append(d.getJSONArray("precipitation_probability_max").optInt(0,0)).append("% · σύνολο ")
      .append(fmt1(d.getJSONArray("precipitation_sum").optDouble(0,0))).append(" mm · UV max ")
      .append(fmt1(d.getJSONArray("uv_index_max").optDouble(0,0))).append("\n");
   String sunrise=d.getJSONArray("sunrise").optString(0,"");String sunset=d.getJSONArray("sunset").optString(0,"");
   out.append("🌅 Ανατολή ").append(sunrise.length()>=16?sunrise.substring(11,16):"—")
      .append(" · 🌇 Δύση ").append(sunset.length()>=16?sunset.substring(11,16):"—")
      .append(" · περιοχή: ").append(place[3]).append("\n");
   // Next hours from now
   out.append("Επόμενες ώρες:\n");
   JSONArray ht=h.getJSONArray("time"),htemp=h.getJSONArray("temperature_2m"),hcode=h.getJSONArray("weather_code"),
             hprob=h.getJSONArray("precipitation_probability"),hwind=h.getJSONArray("wind_speed_10m");
   String nowHour=new SimpleDateFormat("yyyy-MM-dd'T'HH",Locale.US).format(new Date());
   nowHour=nowHour.substring(0,13);
   int start=0;for(int k=0;k<ht.length();k++){if(ht.getString(k).startsWith(nowHour)){start=k;break;}}
   int shown=0;
   for(int k=start;k<ht.length()&&shown<8;k+=2){
    String t=ht.getString(k);int hc=hcode.optInt(k,3);
    out.append(t.length()>=16?t.substring(11,16):t).append("  ")
       .append(weatherIcon(hc,!(t.length()>=13&&(Integer.parseInt(t.substring(11,13))<7||Integer.parseInt(t.substring(11,13))>=20)))).append(" ").append(Math.round(htemp.optDouble(k,0))).append("° ")
       .append(weatherCond(hc)).append(" · βροχή ").append(hprob.optInt(k,0))
       .append("% · άνεμος ").append(Math.round(hwind.optDouble(k,0))).append(" km/h\n");
    shown++;
   }
   out.append("Επόμενες 7 ημέρες:\n");
   JSONArray dt=d.getJSONArray("time"),dcode=d.getJSONArray("weather_code"),
             dmax=d.getJSONArray("temperature_2m_max"),dmin=d.getJSONArray("temperature_2m_min"),
             dprob=d.getJSONArray("precipitation_probability_max"),dsum=d.getJSONArray("precipitation_sum"),
             dwind=d.getJSONArray("wind_speed_10m_max");
   SimpleDateFormat inF=new SimpleDateFormat("yyyy-MM-dd",Locale.US);
   SimpleDateFormat outF=new SimpleDateFormat("EEE d/M",new Locale("el","GR"));
   for(int k=0;k<Math.min(7,dt.length());k++){
    String day=dt.getString(k);
    try{day=outF.format(inF.parse(day));}catch(Exception e){}
    int dc=dcode.optInt(k,3);
    out.append(day).append("  ").append(weatherIcon(dc,true)).append(" ")
       .append(Math.round(dmin.optDouble(k,0))).append("–").append(Math.round(dmax.optDouble(k,0))).append("°C ")
       .append(weatherCond(dc)).append(" · βροχή ").append(dprob.optInt(k,0)).append("% (")
       .append(fmt1(dsum.optDouble(k,0))).append(" mm) · άνεμος έως ")
       .append(Math.round(dwind.optDouble(k,0))).append(" km/h");
    if(k<Math.min(7,dt.length())-1)out.append("\n");
   }
   return out.toString();
  }catch(Exception e){return place[0]+": καιρός μη διαθέσιμος τώρα\nΕλέγξτε το ίντερνετ και πατήστε Ανανέωση.";}
 }
 String strip(String s){return s.replace("<![CDATA[","").replace("]]>","").replaceAll("<[^>]+>","").replace("&amp;","&").replace("&quot;","\"").replace("&#39;","'").replace("&apos;","'").trim();}
 static class NewsItem{long when;String title,link,desc="",source="";NewsItem(long w,String t){when=w;title=t;link="";}NewsItem(long w,String t,String l){when=w;title=t;link=l==null?"":l;}NewsItem(long w,String t,String l,String d,String src){when=w;title=t;link=l==null?"":l;desc=d==null?"":d;source=src==null?"":src;}}
 String rssLink(String part){
  try{if(part.contains("<link>"))return strip(part.split("<link>")[1].split("</link>")[0]);}catch(Exception e){}
  try{java.util.regex.Matcher m=java.util.regex.Pattern.compile("<link[^>]*href=\"([^\"]+)\"").matcher(part);
   if(m.find())return strip(m.group(1));}catch(Exception e){}
  return "";}
 String rssTag(String part,String tag){
  try{String open="<"+tag+">";if(part.contains(open))
   return part.split(java.util.regex.Pattern.quote(open))[1].split("</"+tag+">")[0];}catch(Exception e){}
  try{java.util.regex.Matcher m=java.util.regex.Pattern.compile("(?is)<"+tag+"[^>]*>(.*?)</"+tag+">").matcher(part);
   if(m.find())return m.group(1);}catch(Exception e){}
  return "";}
 String rssDesc(String part){
  String full=rssTag(part,"content:encoded");
  String d=htmlToParagraphs(full);
  if(d.length()<240){String dd=htmlToParagraphs(rssTag(part,"description"));
   if(dd.length()>d.length())d=dd;}
  d=sanitizeArticle(d);
  if(d.contains("news.google.")||d.length()<40)return "";
  return d;}
 long parsePubDate(String x){
  if(x==null)return 0;x=x.trim();
  String[] pats={"EEE, dd MMM yyyy HH:mm:ss zzz","EEE, dd MMM yyyy HH:mm:ss Z","EEE, d MMM yyyy HH:mm:ss zzz","EEE, dd MMM yyyy HH:mm zzz","yyyy-MM-dd'T'HH:mm:ssZ","yyyy-MM-dd'T'HH:mm:ss.SSSZ","yyyy-MM-dd HH:mm:ss"};
  for(String pat:pats){try{SimpleDateFormat f=new SimpleDateFormat(pat,Locale.US);f.setLenient(true);return f.parse(x).getTime();}catch(Exception e){}}
  try{String iso=x.replace("Z","+0000").replaceAll("([+-]\\d\\d):(\\d\\d)$","$1$2");
   SimpleDateFormat f=new SimpleDateFormat("yyyy-MM-dd'T'HH:mm:ssZ",Locale.US);return f.parse(iso).getTime();}catch(Exception e){}
  return 0;
 }
 boolean isTodayAthens(long when){
  if(when<=0)return false;
  TimeZone tz=TimeZone.getTimeZone("Europe/Athens");
  Calendar today=Calendar.getInstance(tz),c=Calendar.getInstance(tz);
  c.setTimeInMillis(when);
  return c.get(Calendar.YEAR)==today.get(Calendar.YEAR)
   &&c.get(Calendar.DAY_OF_YEAR)==today.get(Calendar.DAY_OF_YEAR)
   &&when<=System.currentTimeMillis()+10*60*1000;
 }
 // v4.6: direct Greek RSS (publisher feeds with description /
 // content:encoded), so opening a headline always has text.
 // v4.7: NO Google News supplement (it brought script garbage).
 void addRss(List<NewsItem> items,java.util.HashSet<String> seen,String url,String source,boolean todayOnly){
  try{
   String x=fetch(url);if(x==null||!x.contains("<item"))return;
   String[] parts=x.split("<item[ >]");
   for(int i=1;i<parts.length;i++){
    String part=parts[i];
    String t=cleanHtmlText(rssTag(part,"title"));
    if(t.isEmpty())continue;
    String key=t.toLowerCase(new Locale("el")).replaceAll("[^\\p{L}\\p{N}]","");
    if(seen.contains(key))continue;
    long when=parsePubDate(strip(rssTag(part,"pubDate")));
    if(when<=0)when=parsePubDate(strip(rssTag(part,"dc:date")));
    if(todayOnly&&!isTodayAthens(when))continue;
    String link=rssLink(part);
    if(link.isEmpty())link=strip(rssTag(part,"guid"));
    if(link.contains("news.google."))continue; // v4.7 direct RSS only
    seen.add(key);
    String title=source.isEmpty()||t.contains(" - "+source)?t:t+" - "+source;
    items.add(new NewsItem(when,title,link,rssDesc(part),source));
   }
  }catch(Exception e){}
 }
 void addRssToday(List<NewsItem> items,java.util.HashSet<String> seen,String url){
  addRss(items,seen,url,"",true);}
 String newsText(){
  List<NewsItem> items=new ArrayList<>();java.util.HashSet<String> seen=new java.util.HashSet<>();
  addRss(items,seen,"https://www.in.gr/feed/","in.gr",false);
  addRss(items,seen,"https://www.iefimerida.gr/rss.xml","iefimerida",false);
  addRss(items,seen,"https://www.protothema.gr/rss","protothema",false);
  addRss(items,seen,"https://www.ertnews.gr/feed/","ertnews",false);
  addRss(items,seen,"https://www.newsit.gr/feed/","newsit",false);
  addRss(items,seen,"https://www.kathimerini.gr/feed/","Καθημερινή",false);
  addRss(items,seen,"https://www.tovima.gr/feed/","Το Βήμα",false);
  Collections.sort(items,(a,b)->Long.compare(b.when,a.when));
  newsList=new ArrayList<>(items.subList(0,Math.min(15,items.size())));
  if(newsList.isEmpty())return "Ειδήσεις μη διαθέσιμες τώρα";
  StringBuilder out=new StringBuilder();
  for(NewsItem n:newsList)out.append("• ").append(n.title).append("\n");
  return out.toString().trim();}
 String sportNewsText(){
  List<NewsItem> items=new ArrayList<>();java.util.HashSet<String> seen=new java.util.HashSet<>();
  addRss(items,seen,"https://www.eurohoops.net/el/feed/","Eurohoops",true);
  addRss(items,seen,"https://www.gazzetta.gr/rss.xml","Gazzetta",true);
  addRss(items,seen,"https://www.sport24.gr/rss.xml","Sport24",true);
  addRss(items,seen,"https://www.sdna.gr/rss.xml","SDNA",true);
  addRss(items,seen,"https://www.sport-fm.gr/rss.xml","ΣΠΟΡ FM",true);
  addRss(items,seen,"https://www.athletiko.gr/rss.xml","Athletiko",true);
  addRss(items,seen,"https://www.novasports.gr/feed/","Novasports",true);
  addRss(items,seen,"https://www.to10.gr/feed/","ΤΟ10",true);
  // v4.7: direct publisher RSS only, no Google News supplement
  Collections.sort(items,(a,b)->Long.compare(b.when,a.when));
  // v7.59: chosen team first (keyword match in title/desc; RSS
  // feeds carry no team field, so this prioritises and then
  // fills with the rest instead of pretending a hard filter).
  if(!team().equals("Όλες")){
   List<NewsItem> first=new ArrayList<>(),rest=new ArrayList<>();
   for(NewsItem n:items)(teamNewsHit(n,team())?first:rest).add(n);
   items=new ArrayList<>(first);items.addAll(rest);
  }
  sportList=new ArrayList<>(items.subList(0,Math.min(14,items.size())));
  if(sportList.isEmpty())return "Δεν βρέθηκαν σημερινές αθλητικές ειδήσεις ακόμα.\nΠατήστε Ανανέωση αργότερα.";
  StringBuilder out=new StringBuilder();
  SimpleDateFormat tf=new SimpleDateFormat("HH:mm",new Locale("el","GR"));
  tf.setTimeZone(TimeZone.getTimeZone("Europe/Athens"));
  for(int i=0;i<sportList.size();i++){
   NewsItem n=sportList.get(i);
   out.append("• ").append(n.when>0?tf.format(new Date(n.when))+"  ":"").append(n.title);
   if(i<sportList.size()-1)out.append("\n");
  }
  return out.toString();
 }
 boolean pendingGoogle=false;
 // v3.9: proper Google connection. Previously permissions were
 // requested and accounts queried immediately, before the user
 // granted them, so getAccountsByType returned empty on Android TV
 // ("δεν βρέθηκε λογαριασμός") even with a Google account on the TV.
 // Now: wait for the permission result, then use the system account
 // picker (works without GET_ACCOUNTS), offer Add Account when the
 // TV truly has none, and launch Gmail consent when required.
 void connectGoogle(){
  if(Build.VERSION.SDK_INT>=23&&(checkSelfPermission("android.permission.GET_ACCOUNTS")!=PackageManager.PERMISSION_GRANTED
      ||checkSelfPermission("android.permission.READ_CALENDAR")!=PackageManager.PERMISSION_GRANTED)){
   pendingGoogle=true;
   requestPermissions(new String[]{"android.permission.GET_ACCOUNTS","android.permission.READ_CALENDAR","android.permission.WRITE_CALENDAR"},42);
   Toast.makeText(this,"Δώστε άδεια λογαριασμών/ημερολογίου για να συνεχίσει η σύνδεση Google",Toast.LENGTH_LONG).show();
   return;
  }
  launchGooglePicker();
 }
 public void onRequestPermissionsResult(int req,String[] perms,int[] res){
  super.onRequestPermissionsResult(req,perms,res);
  if(req==42&&pendingGoogle){
   pendingGoogle=false;
   // The system picker works even if GET_ACCOUNTS was denied;
   // calendar simply stays unavailable until READ_CALENDAR is granted.
   launchGooglePicker();
  }
 }
 void launchGooglePicker(){
  try{
   Intent pick=AccountManager.newChooseAccountIntent(null,null,new String[]{"com.google"},null,null,null,null);
   startActivityForResult(pick,79);
  }catch(Exception e){fallbackGoogleAccounts();}
 }
 void fallbackGoogleAccounts(){
  try{Account[] acc=AccountManager.get(this).getAccountsByType("com.google");
   if(acc.length>0){
    String[] names=new String[acc.length];for(int i=0;i<acc.length;i++)names[i]=acc[i].name;
    showList("Επιλογή Google λογαριασμού",names,w->googleChosen(names[w]));
    return;
   }
  }catch(Exception e){}
  showList("Google λογαριασμός",new String[]{"Προσθήκη Google λογαριασμού στη TV","Άκυρο"},w->{
   if(w!=0)return;
   try{Intent add=new Intent(android.provider.Settings.ACTION_ADD_ACCOUNT);
    add.putExtra(android.provider.Settings.EXTRA_ACCOUNT_TYPES,new String[]{"com.google"});
    startActivity(add);
    Toast.makeText(this,"Προσθέστε τον λογαριασμό και μετά πατήστε ξανά Σύνδεση Google",Toast.LENGTH_LONG).show();
   }catch(Exception e){Toast.makeText(this,"Ρυθμίσεις TV → Λογαριασμοί → Προσθήκη Google, μετά ξανά Σύνδεση Google",Toast.LENGTH_LONG).show();}
  });
 }
 void googleChosen(String name){
  if(name==null||name.isEmpty()){fallbackGoogleAccounts();return;}
  sp.edit().putString("gaccount",name).apply();
  Toast.makeText(this,"Συνδέθηκε: "+name,Toast.LENGTH_SHORT).show();
  requestGmailConsent(name);
  loadAll();
 }
 static final String G_SCOPE="oauth2:https://www.googleapis.com/auth/gmail.readonly";
 static final String CAL_SCOPE="oauth2:https://www.googleapis.com/auth/calendar.readonly";
 Intent pendingConsent=null;
 Account googleAccount(String name){
  // v4.5 BUGFIX: getAccountsByType() returns nothing on Android TV
  // unless GET_ACCOUNTS is granted AND the account is visible to
  // this app, so consent/token silently did nothing. A constructed
  // Account for the picked name works with getAuthToken directly.
  return new Account(name,"com.google");
 }
 void requestGmailConsent(String name){
  Toast.makeText(this,"Επιβεβαίωση άδειας Google (Gmail)…",Toast.LENGTH_SHORT).show();
  try{
   AccountManager.get(this).getAuthToken(googleAccount(name),G_SCOPE,null,this,
    future->{try{Bundle b=future.getResult();
      Intent consent=b==null?null:(Intent)b.getParcelable(AccountManager.KEY_INTENT);
      String tok=b==null?null:b.getString(AccountManager.KEY_AUTHTOKEN);
      if(consent!=null)startActivityForResult(consent,80);
      else if(tok!=null){Toast.makeText(this,"Άδεια Gmail ενεργή ✓",Toast.LENGTH_SHORT).show();loadAll();}
      else{Toast.makeText(this,"Η Google δεν έδωσε άδεια Gmail API — ενεργοποιήστε τις email ειδοποιήσεις",Toast.LENGTH_LONG).show();openNotifAccess();}
     }catch(Exception e){
      // v4.9: unregistered OAuth client -> token refused here.
      String m=e.getMessage();if(m!=null&&m.length()>90)m=m.substring(0,90);
      Toast.makeText(this,"Gmail API: "+e.getClass().getSimpleName()+(m==null?"":" · "+m)+" — πάμε στις email ειδοποιήσεις",Toast.LENGTH_LONG).show();
      openNotifAccess();
     }},null);
  }catch(Exception e){Toast.makeText(this,"Άδεια Gmail: "+e.getClass().getSimpleName(),Toast.LENGTH_LONG).show();openNotifAccess();}
 }
 boolean notifAccessEnabled(){
  try{String v=android.provider.Settings.Secure.getString(getContentResolver(),"enabled_notification_listeners");
   return v!=null&&v.contains(getPackageName());}catch(Exception e){return false;}
 }
 void openNotifAccess(){
  if(notifAccessEnabled()){Toast.makeText(this,"Email ειδοποιήσεις ήδη ενεργές ✓ Τα πρόσφατα email φαίνονται στο Ημερολόγιο/Gmail",Toast.LENGTH_LONG).show();loadAll();return;}
  try{Intent i=new Intent("android.settings.ACTION_NOTIFICATION_LISTENER_SETTINGS");
   i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);startActivity(i);
   Toast.makeText(this,"Ενεργοποιήστε «Ελληνικός TV Launcher» για να φαίνονται τα email",Toast.LENGTH_LONG).show();return;
  }catch(Exception e){}
  try{startActivity(new Intent(android.provider.Settings.ACTION_SETTINGS));
   Toast.makeText(this,"Ρυθμίσεις → Ειδοποιήσεις → Πρόσβαση ειδοποιήσεων → Ελληνικός TV Launcher",Toast.LENGTH_LONG).show();
  }catch(Exception e){Toast.makeText(this,"Ρυθμίσεις TV → Ειδοποιήσεις → Πρόσβαση ειδοποιήσεων → Ελληνικός TV Launcher",Toast.LENGTH_LONG).show();}
 }
 List<String> mailNotifLines(){
  List<String> out=new ArrayList<>();
  String raw=sp.getString("mailnotifs","");
  if(raw==null||raw.isEmpty())return out;
  for(String rec:raw.split("\n")){
   String[] f=rec.split("\\|",3);if(f.length<3)continue;
   String t=f[1].trim(),x=f[2].trim();
   if(t.isEmpty()&&x.isEmpty())continue;
   String line="✉ "+(t.isEmpty()?"Email":t);
   if(!x.isEmpty()&&!x.equals(t))line+=" — "+x;
   if(line.length()>110)line=line.substring(0,110)+"…";
   out.add(line);if(out.size()>=5)break;
  }
  return out;
 }
 public static class MailListener extends NotificationListenerService{
  void handle(StatusBarNotification sbn){
   try{
    if(sbn==null)return;
    String pkg=sbn.getPackageName();
    if(!("com.google.android.gm".equals(pkg)||"com.google.android.gm.lite".equals(pkg)
      ||"com.microsoft.office.outlook".equals(pkg)||"com.yahoo.mobile.client.android.mail".equals(pkg)))return;
    Notification n=sbn.getNotification();if(n==null)return;
    if((n.flags&Notification.FLAG_GROUP_SUMMARY)!=0)return;
    Bundle ex=n.extras;if(ex==null)return;
    CharSequence title=ex.getCharSequence(Notification.EXTRA_TITLE);
    CharSequence text=ex.getCharSequence(Notification.EXTRA_BIG_TEXT);
    if(text==null||text.length()==0)text=ex.getCharSequence(Notification.EXTRA_TEXT);
    String t=title==null?"":title.toString().replaceAll("[\\r\\n|]+"," ").trim();
    String x=text==null?"":text.toString().replaceAll("[\\r\\n|]+"," ").trim();
    if(t.isEmpty()&&x.isEmpty())return;
    if(t.equalsIgnoreCase("Gmail")&&x.isEmpty())return;
    SharedPreferences sp=getSharedPreferences("gr",MODE_PRIVATE);
    String rec=System.currentTimeMillis()+"|"+t+"|"+x;
    String old=sp.getString("mailnotifs","");
    StringBuilder sb=new StringBuilder(rec);int kept=1;
    if(old!=null)for(String r:old.split("\n")){
     if(r.isEmpty()||kept>=6)continue;
     String[] f=r.split("\\|",3);
     if(f.length>=3&&f[1].equals(t)&&f[2].equals(x))continue;
     sb.append("\n").append(r);kept++;
    }
    sp.edit().putString("mailnotifs",sb.toString()).apply();
   }catch(Exception e){}
  }
  public void onNotificationPosted(StatusBarNotification sbn){handle(sbn);}
  public void onListenerConnected(){
   try{StatusBarNotification[] act=getActiveNotifications();
    if(act!=null)for(int i=act.length-1;i>=0;i--)handle(act[i]);}catch(Exception e){}
  }
 }
 String googleToken(String accName,StringBuilder err){return googleToken(accName,G_SCOPE,err);}
 String googleToken(String accName,String scope,StringBuilder err){
  try{
   Bundle b=AccountManager.get(this).getAuthToken(googleAccount(accName),scope,null,this,null,null).getResult();
   String tok=b==null?null:b.getString(AccountManager.KEY_AUTHTOKEN);
   if(tok==null){
    Intent consent=b==null?null:(Intent)b.getParcelable(AccountManager.KEY_INTENT);
    if(consent!=null){pendingConsent=consent;err.append("χρειάζεται επιβεβαίωση άδειας");}
    else err.append("η Google δεν έδωσε token");
   }
   return tok;
  }catch(Exception e){
   String m=e.getMessage();
   err.append(e.getClass().getSimpleName());
   if(m!=null&&!m.isEmpty())err.append(" · ").append(m.length()>70?m.substring(0,70):m);
   return null;}
 }
 JSONObject googleJson(String url,String accName,String scope)throws Exception{
  StringBuilder err=new StringBuilder();
  String tok=googleToken(accName,scope,err);
  if(tok==null)throw new Exception(err.toString());
  try{return httpGetJson(url,tok);}
  catch(Exception e){
   String m=e.getMessage()==null?"":e.getMessage();
   if(!m.contains("401"))throw e;
   try{AccountManager.get(this).invalidateAuthToken("com.google",tok);}catch(Exception e2){}
   StringBuilder err2=new StringBuilder();
   String tok2=googleToken(accName,scope,err2);
   if(tok2==null)throw new Exception(err2.toString());
   return httpGetJson(url,tok2);
  }
 }
 JSONObject httpGetJson(String url,String tok)throws Exception{
  HttpURLConnection c=(HttpURLConnection)new URL(url).openConnection();
  c.setRequestProperty("Authorization","Bearer "+tok);
  c.setConnectTimeout(8000);c.setReadTimeout(8000);
  int code=c.getResponseCode();
  InputStream in=code>=200&&code<300?c.getInputStream():c.getErrorStream();
  StringBuilder sb=new StringBuilder();
  if(in!=null){BufferedReader br=new BufferedReader(new InputStreamReader(in,"UTF-8"));
   char[] buf=new char[8192];int n;while((n=br.read(buf))>0&&sb.length()<400000)sb.append(buf,0,n);br.close();}
  c.disconnect();
  if(code<200||code>=300){
   String detail="";
   try{JSONObject eo=new JSONObject(sb.toString()).optJSONObject("error");
    if(eo!=null){detail=eo.optString("message",eo.optString("status",""));
     if(detail.length()>90)detail=detail.substring(0,90);}}catch(Exception e){}
   throw new Exception("HTTP "+code+(detail.isEmpty()?"":" · "+detail));
  }
  return new JSONObject(sb.toString());
 }
 String googleText(){
  String accName=sp.getString("gaccount",null);
  if(accName==null){
   StringBuilder nb=new StringBuilder("Κανένα γεγονός · πατήστε Ρυθμίσεις → Σύνδεση Google\n");
   List<String> nn=mailNotifLines();
   if(!nn.isEmpty()){nb.append("✉ Gmail — πρόσφατα email (ειδοποιήσεις):\n");for(String nl:nn)nb.append(nl).append("\n");}
   else if(!notifAccessEnabled())nb.append("✉ Gmail: πατήστε αυτή τη σειρά για ενεργοποίηση email (ειδοποιήσεις)");
   return nb.toString().trim();
  }
  StringBuilder out=new StringBuilder(accName+"\n");
  long now=System.currentTimeMillis();long end=now+7L*24*3600*1000;
  SimpleDateFormat ef=new SimpleDateFormat("EEE d/M HH:mm",new Locale("el","GR"));
  ef.setTimeZone(TimeZone.getTimeZone("Europe/Athens"));
  // 1) Device calendar provider: enable sync/visibility + request
  //    a sync, because on Mi Box the calendar often exists but is
  //    not synced, so Instances came back empty ("κανένα γεγονός")
  //    even though the account has events.
  List<String> localEvents=new ArrayList<>();int calCount=0;
  boolean calPerm=Build.VERSION.SDK_INT<23||checkSelfPermission("android.permission.READ_CALENDAR")==PackageManager.PERMISSION_GRANTED;
  if(calPerm){
   try{
    Cursor cc=getContentResolver().query(CalendarContract.Calendars.CONTENT_URI,
     new String[]{CalendarContract.Calendars._ID,CalendarContract.Calendars.ACCOUNT_NAME},null,null,null);
    if(cc!=null){while(cc.moveToNext()){calCount++;
      try{ContentValues v=new ContentValues();
       v.put(CalendarContract.Calendars.SYNC_EVENTS,1);
       v.put(CalendarContract.Calendars.VISIBLE,1);
       getContentResolver().update(CalendarContract.Calendars.CONTENT_URI,v,
        CalendarContract.Calendars._ID+"=?",new String[]{""+cc.getLong(0)});}catch(Exception e){}
     }cc.close();}
    try{Bundle ex=new Bundle();
     ex.putBoolean(ContentResolver.SYNC_EXTRAS_MANUAL,true);
     ex.putBoolean(ContentResolver.SYNC_EXTRAS_EXPEDITED,true);
     ContentResolver.requestSync(googleAccount(accName),"com.android.calendar",ex);}catch(Exception e){}
    Cursor c=getContentResolver().query(CalendarContract.Instances.CONTENT_URI.buildUpon().appendPath(""+now).appendPath(""+end).build(),
     new String[]{CalendarContract.Instances.TITLE,CalendarContract.Instances.BEGIN},null,null,CalendarContract.Instances.BEGIN+" ASC");
    if(c!=null){while(c.moveToNext()&&localEvents.size()<6){
      String t=c.getString(0);long b=c.getLong(1);
      localEvents.add("📅 "+ef.format(new Date(b))+"  "+(t==null?"(χωρίς τίτλο)":t));}c.close();}
   }catch(Exception e){}
  }
  // 2) OAuth token (Gmail + Calendar read-only, one consent).
  StringBuilder tokErr=new StringBuilder();
  String tok=googleToken(accName,CAL_SCOPE,tokErr);
  // 3) Calendar: local provider first, Google Calendar API fallback
  //    (works even when the TV never syncs the device calendar).
  List<String> events=new ArrayList<>(localEvents);
  String calErr="";
  if(events.isEmpty()){
   try{
    SimpleDateFormat rf=new SimpleDateFormat("yyyy-MM-dd'T'HH:mm:ss'Z'",Locale.US);
    rf.setTimeZone(TimeZone.getTimeZone("UTC"));
    String u="https://www.googleapis.com/calendar/v3/calendars/primary/events?singleEvents=true&orderBy=startTime&maxResults=8"
     +"&timeMin="+URLEncoder.encode(rf.format(new Date(now)),"UTF-8")
     +"&timeMax="+URLEncoder.encode(rf.format(new Date(end)),"UTF-8");
    JSONArray items=googleJson(u,accName,CAL_SCOPE).optJSONArray("items");
    if(items!=null)for(int i=0;i<items.length()&&events.size()<6;i++){
     JSONObject it=items.getJSONObject(i);
     JSONObject st=it.optJSONObject("start");if(st==null)continue;
     String when=st.optString("dateTime",st.optString("date",""));
     long ms=0;
     try{ms=new SimpleDateFormat("yyyy-MM-dd'T'HH:mm:ssXXX",Locale.US).parse(when).getTime();}
     catch(Exception e){try{ms=new SimpleDateFormat("yyyy-MM-dd",Locale.US).parse(when).getTime();}catch(Exception e2){}}
     String sum=it.optString("summary","(χωρίς τίτλο)");
     events.add("📅 "+(ms>0?ef.format(new Date(ms)):when)+"  "+sum);
    }
   }catch(Exception e){calErr=e.getMessage()==null?e.getClass().getSimpleName():e.getMessage();
    if(calErr.contains("401")){try{AccountManager.get(this).invalidateAuthToken("com.google",tok);}catch(Exception e2){}}}
  }
  if(!calPerm)out.append("📅 Ημερολόγιο: δώστε άδεια από Ρυθμίσεις → Σύνδεση Google\n");
  else if(!events.isEmpty()){for(String e:events)out.append(e).append("\n");}
  else out.append("📅 Κανένα γεγονός τις επόμενες 7 ημέρες")
        .append(calCount==0?" (δεν βρέθηκε ημερολόγιο στη συσκευή)":"")
        .append(!calErr.isEmpty()?" ("+calErr+")":"").append("\n");
  // 4) Gmail unread + recent subjects. v4.9: Gmail API token is
  //    refused for unregistered OAuth clients, so on any failure
  //    fall back to email notifications (notification access),
  //    which works on Android TV without Google registration.
  String gmailErr="";
  boolean gmailOk=false;
  try{
   JSONObject o=googleJson("https://gmail.googleapis.com/gmail/v1/users/me/labels/INBOX",accName,G_SCOPE);
   out.append("✉ Gmail αδιάβαστα: ").append(o.optInt("messagesUnread",0)).append("\n");
   gmailOk=true;
   try{
    JSONArray msgs=googleJson("https://gmail.googleapis.com/gmail/v1/users/me/messages?maxResults=5&q=in%3Ainbox",accName,G_SCOPE).optJSONArray("messages");
    if(msgs!=null)for(int mi=0;mi<msgs.length();mi++){
     String mid=msgs.getJSONObject(mi).optString("id","");
     if(mid.isEmpty())continue;
     JSONObject mo=googleJson("https://gmail.googleapis.com/gmail/v1/users/me/messages/"+mid+"?format=metadata&metadataHeaders=Subject&metadataHeaders=From",accName,G_SCOPE);
     JSONArray hdrs=mo.optJSONObject("payload")==null?null:mo.optJSONObject("payload").optJSONArray("headers");
     String subj="",from="";
     if(hdrs!=null)for(int hi=0;hi<hdrs.length();hi++){JSONObject h=hdrs.getJSONObject(hi);
      if(h.optString("name").equalsIgnoreCase("Subject"))subj=h.optString("value");
      if(h.optString("name").equalsIgnoreCase("From"))from=h.optString("value");}
     if(subj.isEmpty())subj=mo.optString("snippet","(χωρίς θέμα)");
     int lt=from.indexOf('<');if(lt>0)from=from.substring(0,lt).trim();
     out.append("✉ ").append(subj);
     if(!from.isEmpty())out.append(" — ").append(from);
     out.append("\n");
    }
   }catch(Exception e){}
  }catch(Exception e){
   gmailErr=e.getMessage()==null?e.getClass().getSimpleName():e.getMessage();
  }
  if(!gmailOk){
   List<String> notifs=mailNotifLines();
   if(!notifs.isEmpty()){
    out.append("✉ Gmail — πρόσφατα email (ειδοποιήσεις):\n");
    for(String nl:notifs)out.append(nl).append("\n");
   }else if(notifAccessEnabled()){
    out.append("✉ Gmail: κανένα νέο email στις ειδοποιήσεις ακόμα — θα φανεί εδώ όταν έρθει\n");
   }else{
    out.append("✉ Gmail: πατήστε αυτή τη σειρά για ενεργοποίηση email (ειδοποιήσεις)\n");
    out.append("✉ Η Google δεν δίνει άδεια Gmail σε μη εγγεγραμμένη εφαρμογή");
    if(!gmailErr.isEmpty())out.append(" (").append(gmailErr).append(")");
    out.append("\n");
   }
  }
  return out.toString().trim();
 }

 // v4.8: correct Athletiko widget API (old /api/matches 404'd,
 // so live score/minute never arrived). Nested home_team.name,
 // home_score, status/match_status, time=mm:ss elapsed.
 JSONArray athletikoMatches(){
  JSONArray all=new JSONArray();
  try{
   SimpleDateFormat df=new SimpleDateFormat("yyyy-MM-dd");
   df.setTimeZone(TimeZone.getTimeZone("Europe/Athens"));
   Calendar c=Calendar.getInstance(TimeZone.getTimeZone("Europe/Athens"));
   for(int d=0;d<2;d++){
    String j=fetch("https://widgetapi.athletiko.gr/widget/matches/daily/"+df.format(c.getTime()));
    try{JSONArray a=new JSONArray(j);for(int i=0;i<a.length();i++)all.put(a.get(i));}catch(Exception e){}
    c.add(Calendar.DAY_OF_YEAR,-1);
   }
  }catch(Exception e){}
  return all;
 }
 String nestedName(JSONObject m,String k){
  try{JSONObject o=m.optJSONObject(k);if(o!=null)return o.optString("name","");}catch(Exception e){}
  return m.optString(k,"");
 }
 boolean isLiveStatus(String st){
  String x=st==null?"":st.toLowerCase(new Locale("el"));
  return x.contains("live")||x.contains("progress")||x.contains("half")||x.contains("period")
   ||x.contains("quarter")||x.contains("overtime")||x.contains("break");
 }
 String periodLabel(String ms){
  if(ms==null)return "";
  String x=ms.toLowerCase(new Locale("el"));
  if(x.equals("halftime"))return "Ημίχρονο";
  if(x.equals("1st_half"))return "1ο ημ.";
  if(x.equals("2nd_half"))return "2ο ημ.";
  if(x.equals("1st_quarter"))return "1η περ.";
  if(x.equals("2nd_quarter"))return "2η περ.";
  if(x.equals("3rd_quarter"))return "3η περ.";
  if(x.equals("4th_quarter"))return "4η περ.";
  if(x.equals("overtime"))return "Παράταση";
  if(x.contains("ended")||x.contains("closed")||x.contains("finished"))return "Τελικό";
  return "";
 }
 // minute/clock from Athletiko time "mm:ss" elapsed
 String matchClock(JSONObject m){
  String ms=m.optString("match_status",m.optString("status",""));
  if(ms.equalsIgnoreCase("halftime"))return "Ημίχρονο";
  String t=m.optString("time","");
  java.util.regex.Matcher mm=java.util.regex.Pattern.compile("^(\\d{1,3}):([0-5]\\d)$").matcher(t==null?"":t.trim());
  if(!mm.matches())return periodLabel(ms);
  int sec=Integer.parseInt(mm.group(1))*60+Integer.parseInt(mm.group(2));
  String sport=nestedName(m,"sport");
  if(sport.contains("Μπάσκετ")){
   int q=ms.equals("1st_quarter")?1:ms.equals("2nd_quarter")?2:ms.equals("3rd_quarter")?3:ms.equals("4th_quarter")?4:0;
   if(q==0)return periodLabel(ms);
   String comp=nestedName(m,"competition");
   int qlen=comp.toUpperCase(new Locale("el")).contains("NBA")?12:10;
   int rem=q*qlen*60-sec;
   if(rem<0||rem>qlen*60)return periodLabel(ms);
   return periodLabel(ms)+" ⏱"+(rem/60)+":"+String.format("%02d",rem%60);
  }
  if(sport.contains("Ποδόσφαιρο")){
   int mn=sec/60+1;
   return "⏱"+(mn>90?"90+"+(mn-90):String.valueOf(mn))+"′";
  }
  return "⏱"+mm.group(1)+":"+mm.group(2);
 }

 long startMillis(JSONObject m){
  try{SimpleDateFormat in=new SimpleDateFormat("yyyy-MM-dd'T'HH:mm:ss");
   in.setTimeZone(TimeZone.getTimeZone("UTC"));
   return in.parse(m.optString("start_time","").substring(0,19)).getTime();
  }catch(Exception e){return Long.MAX_VALUE;}
 }
 // v6.2: Live score "Oles / Ola" must really show ALL teams.
 // Before, a stale list filtered to one team (e.g. only
 // Panathinaikos, from yesterday) could stay on screen under an
 // all-teams title: yesterday's matches filled the 12-row cap
 // (sorted earliest-first) and a filter change did not clear
 // the old list while the new fetch was running. Now: only
 // today's matches (Athens day, plus live and tonight's
 // after-midnight starts), live first, then upcoming, then
 // finished most-recent-first with final score, up to 30 rows,
 // and the fetch retries if the team/sport choice changed
 // while it was running, so title and list always match.
 synchronized String scoresText(){
  // v7.66: Live score from ALL broadcasts, no team filter.
  try{
   if(bcList!=null&&!bcList.isEmpty()){
    attachLiveScores(bcList);
    List<BcItem> items=new ArrayList<>(bcList);
    final long nowB=System.currentTimeMillis();
    Collections.sort(items,(x,y)->{
     int xr=x.ended?2:(x.start<=nowB?0:1),yr=y.ended?2:(y.start<=nowB?0:1);
     if(xr!=yr)return Integer.compare(xr,yr);
     return xr==2?Long.compare(y.start,x.start):Long.compare(x.start,y.start);});
    StringBuilder outB=new StringBuilder();List<NewsItem> foundB=new ArrayList<>();
    for(BcItem it:items){
     if(foundB.size()>=40)break;
     String rowB=bcLine(it);
     String detB=bcPlain(rowB)+"\nΚανάλι: "+bcChannel(it.channel)
       +(it.comp!=null&&!it.comp.isEmpty()?"\nΔιοργάνωση: "+it.comp:"");
     foundB.add(new NewsItem(0,rowB,detB));
     if(outB.length()>0)outB.append("\n");outB.append(rowB);
    }
    if(!foundB.isEmpty()){scoreList=foundB;return outB.toString();}
   }
  }catch(Exception e){}
  String outText="";
  for(int attempt=0;attempt<3;attempt++){
   final String teamF="Όλες",sportF="Όλα"; // v7.66 no team filter
   final boolean allTeams=teamF==null||teamF.trim().isEmpty()||teamF.equals("Όλες");
   StringBuilder out=new StringBuilder();
   List<NewsItem> found=new ArrayList<>();
   try{JSONArray a=athletikoMatches();
    List<JSONObject> rows=new ArrayList<>();
    Calendar ath=Calendar.getInstance(TimeZone.getTimeZone("Europe/Athens"));
    ath.set(Calendar.HOUR_OF_DAY,0);ath.set(Calendar.MINUTE,0);
    ath.set(Calendar.SECOND,0);ath.set(Calendar.MILLISECOND,0);
    final long dayStart=ath.getTimeInMillis();
    final long now=System.currentTimeMillis();
    for(int i=0;i<a.length();i++){
     JSONObject m=a.getJSONObject(i);
     boolean live=isLiveStatus(m.optString("match_status",m.optString("status","")));
     long st=startMillis(m);
     if(!live&&(st<dayStart||st>=dayStart+30L*3600*1000))continue;
     rows.add(m);
    }
    Collections.sort(rows,(x,y)->{
     boolean xl=isLiveStatus(x.optString("match_status",x.optString("status","")));
     boolean yl=isLiveStatus(y.optString("match_status",y.optString("status","")));
     if(xl!=yl)return xl?-1:1;
     long xs=startMillis(x),ys=startMillis(y);
     String xst=x.optString("match_status",x.optString("status","")).toLowerCase(new Locale("el"));
     String yst=y.optString("match_status",y.optString("status","")).toLowerCase(new Locale("el"));
     boolean xu=!xl&&(xs>now||xst.contains("not_started")||xst.contains("scheduled"));
     boolean yu=!yl&&(ys>now||yst.contains("not_started")||yst.contains("scheduled"));
     if(xu!=yu)return xu?-1:1;
     return xu?Long.compare(xs,ys):Long.compare(ys,xs);});
    int shown=0;
    for(JSONObject m:rows){if(shown>=30)break;
     String home=nestedName(m,"home_team"),away=nestedName(m,"away_team");
     if(home.isEmpty()||away.isEmpty())continue;
     String league=nestedName(m,"competition"),sport=nestedName(m,"sport");
     String all=(home+" "+away+" "+league+" "+sport).toLowerCase(new Locale("el"));
     // v7.66: all broadcasts/teams/sports, no filter
     boolean hasScore=!m.isNull("home_score")&&!m.isNull("away_score");
     String hs=hasScore?String.valueOf(m.optInt("home_score")):"";
     String as=hasScore?String.valueOf(m.optInt("away_score")):"";
     String st=m.optString("match_status",m.optString("status",""));
     boolean live=isLiveStatus(st);
     String stLow=st.toLowerCase(new Locale("el"));
     boolean ended=stLow.contains("ended")||st.equalsIgnoreCase("aet")
       ||stLow.contains("closed")||stLow.contains("finished");
     String clk=live?matchClock(m):periodLabel(st);
     String hhmm="";
     long startMs=startMillis(m);
     if(startMs!=Long.MAX_VALUE){
      SimpleDateFormat o=new SimpleDateFormat("HH:mm");
      o.setTimeZone(TimeZone.getTimeZone("Europe/Athens"));
      hhmm=o.format(new Date(startMs));}
     String liveInfo2=live?((!clk.isEmpty()?clk+" ":"")+(hasScore?hs+"–"+as:"")).trim():"";
     String row;
     if(live)row="🔴 LIVE "+(liveInfo2.isEmpty()?"":"\u0001"+liveInfo2+"\u0002 ")+home+" – "+away;
     else if(ended&&hasScore)row="Τελικό \u0001"+hs+"–"+as+"\u0002 "+home+" – "+away
       +(!hhmm.isEmpty()?"  •  "+hhmm:"");
     else row=home+" – "+away+(!hhmm.isEmpty()?"  •  "+hhmm:"");
     StringBuilder det=new StringBuilder(bcPlain(row)+"\n");
     if(!league.isEmpty())det.append("Διοργάνωση: ").append(league).append("\n");
     if(!sport.isEmpty())det.append("Άθλημα: ").append(sport).append("\n");
     if(!hhmm.isEmpty())det.append("Έναρξη: ").append(hhmm).append("\n");
     if(!st.isEmpty())det.append("Κατάσταση: ").append(st).append("\n");
     found.add(new NewsItem(0,row,det.toString().trim()));
     out.append(row).append("\n");shown++;}
   }catch(Exception e){}
   // v7.66 no filter change to retry for
   scoreList=found;
   outText=out.length()==0
     ?"Δεν βρέθηκαν σημερινοί αγώνες"
     :out.toString().trim();
   break;
  }
  return outText;}

 // v3.5: upcoming sports broadcasts (Greek teams first, favourite
 // team on top) with start time + TV channel, from the Athletiko TV
 // programme — same source/format the Sports Live page parses.
 static class BcItem{long start;String comp,title,channel;boolean greek,fav,ended;String score="",minute="",sportIcon="",channelLogo="";
  BcItem(long s,String c,String t,String h){start=s;comp=c;title=t;channel=h;}}
 String cleanMd(String x){
  if(x==null)return "";
  return x.replaceAll("(?i)\\s*[/|·-]\\s*image\\b.*$","")
          .replaceAll("(?i)!\\[image\\s*\\d*:\\s*([^\\]|]+)(\\|[^\\]]*)?\\]","$1")
          .replaceAll("(?i)\\[image\\s*\\d*:\\s*([^\\]|]+)(\\|[^\\]]*)?\\]","$1")
          .replaceAll("!\\[([^\\]]*)\\]\\([^)]*\\)","$1")
          .replaceAll("\\[([^\\]]+)\\]\\([^)]*\\)","$1")
          .replaceAll("https?://\\S+","").replace("**","").trim();
 }
 boolean isGreekTeamText(String all){
  String[] keys={"παναθηναϊκ","παναθηναικ","ολυμπιακ","αεκ","παοκ","άρης","αρης",
   "οφη","ατρόμητ","ατρομητ","αστέρας","αστερας","παναιτωλικ","νπσ βόλος","βόλος",
   "λαμία","λαμια","λεβαδειακ","πανσερραϊκ","πανσερραικ","καλλιθέα","καλλιθεα",
   "athens kallithea","ηρακλ","αελ","λάρισ","λαρισ","ιωνικ","απόλλων","απολλων",
   "πας γιάννινα","πας γιαννινα","πας γιάννενα","ξάνθ","ξανθ","πανιώνι","πανιωνι",
   "εθνική ελλάδ","εθνικη ελλαδ","ελλάδα","ελλαδα","περιστέρ","περιστερ",
   "προμηθέ","προμηθε","κολοσσ","μαρούσ","μαρουσ","καρδίτσ","καρδιτσ","λαύρι","λαυρι",
   "μίλων","μιλων","φοίνικας σύρου","φοινικας συρου","κηφισιά","κηφισια","πήγασος",
   "πηγασος","super league","stoiximan gbl","gbl","κύπελλο ελλάδ","κυπελλο ελλαδ",
   "volley league","elite league","super league 2","ελληνικ"};
  for(String k:keys)if(all.contains(k))return true;
  return false;
 }
 boolean bcSportOk(String all){
  String sp2=sport();
  if(sp2.equals("Όλα"))return true;
  String icon=bcSportIcon(all);
  if(sp2.equals("Ποδόσφαιρο"))return icon.equals("⚽");
  if(sp2.equals("Μπάσκετ"))return icon.equals("🏀");
  if(sp2.equals("Βόλεϊ"))return icon.equals("🏐");
  return true;
 }
 // v7.27 (user Mi Box photo 17/12): Απόλλων Σμύρνης–Μπαρτσελόνα
 // water polo showed ⚽ because the source competition text did
 // not contain «πόλο» and unknown sports defaulted to football.
 // Never guess football: explicit sport/competition/source emoji
 // wins, otherwise 🏆. Specific sports are checked before generic
 // league/cup words, which exist in several sports.
 static String bcNormSport(String all){
  if(all==null)return "";
  String s=all.toLowerCase(new Locale("el"));
  s=s.replace("ά","α").replace("έ","ε").replace("ή","η")
     .replace("ί","ι").replace("ό","ο").replace("ύ","υ")
     .replace("ώ","ω").replace("ϊ","ι").replace("ϋ","υ")
     .replace("ς","σ");
  return s.replaceAll("\\s+"," ").trim();
 }
 static boolean bcHasAny(String s,String... keys){
  for(String k:keys)if(s.contains(k))return true;
  return false;
 }
 static String bcSourceSportIcon(String all){
  if(all==null)return "";
  String[] icons={"🤽","🏀","🏐","🤾","🎾","🏓","🏸","⚽","🏈","🏉",
   "🏒","🏑","⚾","🥎","⛳","🏎","🏍","🚴","🏃","🏊","🥊","🥋",
   "🎯","🎱","🤸","⛷","⛵","🚣","🤺","🏹","🏋","🤼","🧗","🏄","🎮"};
  for(String icon:icons)if(all.contains(icon))return icon;
  return "";
 }
 static String bcSportIcon(String all){
  String src=bcSourceSportIcon(all);
  if(!src.isEmpty())return src;
  String s=" "+bcNormSport(all)+" ";
  // Verified fixture from the user's photo: water-polo Euro Cup,
  // whose competition text alone («Euro Cup») is ambiguous with
  // basketball and must not fall through to football.
  if(s.contains("απολλων σμυρνησ")&&s.contains("μπαρτσελονα")
   &&bcHasAny(s,"euro cup","eurocup","ευρωπαϊκο κυπελλο"))return "🤽";
  if(bcHasAny(s,"πολο","water polo","waterpolo","len champions",
    "european aquatics","aquatics","κολυμβητηριο"))return "🤽";
  if(bcHasAny(s,"φουτσαλ","futsal"))return "🥅";
  if(bcHasAny(s,"μπασκετ","basketball","basket","καλαθοσφαιρ",
    "euroleague","euro league basketball","fiba","nba","wnba",
    "stoiximan gbl"," gbl ","acb","elite league","basket league",
    "champions league basketball","eurocup",
    "euro cup basketball"))return "🏀";
  if(bcHasAny(s,"βολει","volleyball","volleyball","volley","πετοσφαιρ",
    "cev ","volley league","beach volley","μπιτσ βολεϊ"))return "🏐";
  if(bcHasAny(s,"χαντμπολ","handball","ehf "))return "🤾";
  if(bcHasAny(s,"επιτραπεζια αντισφαιρ","table tennis","πινγκ πονγκ",
    "ping pong"))return "🏓";
  if(bcHasAny(s,"μπαντμιντον","badminton"))return "🏸";
  if(bcHasAny(s,"τενισ","tennis"," atp "," wta ","davis cup",
    "billie jean king"))return "🎾";
  if(bcHasAny(s,"αμερικανικο ποδοσφαιρο","american football"," nfl "))return "🏈";
  if(bcHasAny(s,"ραγκμπι","rugby"))return "🏉";
  if(bcHasAny(s,"χοκει επι παγου","ice hockey"," nhl "))return "🏒";
  if(bcHasAny(s,"χοκει","field hockey"))return "🏑";
  if(bcHasAny(s,"μπεϊζμπολ","μπεϊζμπολ","baseball"," mlb "))return "⚾";
  if(bcHasAny(s,"σοφτμπολ","softball"))return "🥎";
  if(bcHasAny(s,"γκολφ"," golf "," pga "," lpga "))return "⛳";
  if(bcHasAny(s,"formula 1","formula1"," f1 ","grand prix","motogp",
    "moto gp","wrc","ραλι","rally"))return "🏎";
  if(bcHasAny(s,"μοτοσικλετ","motorcycle","superbike"))return "🏍";
  if(bcHasAny(s,"ποδηλασ","cycling","tour de france","giro d"))return "🚴";
  if(bcHasAny(s,"στιβοσ","athletics","μαραθων","marathon","diamond league"))return "🏃";
  if(bcHasAny(s,"κολυμβησ","swimming"))return "🏊";
  if(bcHasAny(s,"πυγμαχ","boxing","boxe"))return "🥊";
  if(bcHasAny(s," mma ","ufc","τζουντο","judo","ταεκβοντο","taekwondo",
    "καρατε","karate"))return "🥋";
  if(bcHasAny(s,"νταρτσ","darts"))return "🎯";
  if(bcHasAny(s,"σνουκερ","snooker","μπιλιαρδ","billiard"))return "🎱";
  if(bcHasAny(s,"γυμναστικ","gymnastics"))return "🤸";
  if(bcHasAny(s,"σκι","skiing","alpine ski"))return "⛷";
  if(bcHasAny(s,"ιστιοπλο","sailing"))return "⛵";
  if(bcHasAny(s,"κωπηλασ","rowing"))return "🚣";
  if(bcHasAny(s,"ξιφασκ","fencing"))return "🤺";
  if(bcHasAny(s,"τοξοβολ","archery"))return "🏹";
  if(bcHasAny(s,"αρση βαρων","weightlifting"))return "🏋";
  if(bcHasAny(s,"παλη","wrestling"))return "🤼";
  if(bcHasAny(s,"αναρριχησ","climbing"))return "🧗";
  if(bcHasAny(s,"σερφ","surfing"))return "🏄";
  if(bcHasAny(s,"esports","e-sports","gaming"))return "🎮";
  if(bcHasAny(s,"ποδοσφαιρ","football","soccer","uefa",
    "uefa champions league","europa league","conference league",
    "premier league","la liga","serie a","bundesliga","ligue 1",
    "eredivisie","primeira liga","super league 2","super league",
    "κυπελλο ελλαδασ ποδοσφαιρ","fa cup","copa del rey",
    "coppa italia","dfb pokal","world cup","mundial",
    "euro 20","nations league"))return "⚽";
  return "🏆";
 }
 String bcTeams(String title){
  String t=title.replaceAll("\\([^)]*\\)"," ").replaceAll("\\s+"," ").trim();
  t=t.replace(" Tutu Deals","").replace(" Elabet","").replace(" AKTOR","").replace(" Novibet","");
  return t;
 }
 String bcChannel(String ch){
  String c=cleanMd(ch).replaceAll("(?i)^image\\s*\\d*:\\s*","")
    .replaceAll("(?i)\\s*[/|·-]\\s*image\\b.*$","")
    .replaceAll("(?i)\\s+image\\b.*$","")
    .replaceAll("\\s+"," ").trim();
  String up=c.toUpperCase(new Locale("el"));
  // v7.70: pretty full channel names, never cut
  if(up.startsWith("MAGENTA")){
   String r=up.replace(" LEAGUE","").replace("MAGENTA","Magenta")
     .replace("SPORT","Sport").replace("CINEMA","Cinema").replace("TV","TV");
   return r.trim();}
  if(up.startsWith("NOVASPORTS")||up.startsWith("NOVA SPORTS")||up.startsWith("NOVA")){
   String r=up.replace("NOVASPORTS","Novasports").replace("NOVA SPORTS","Novasports")
     .replace("NOVACINEMA","Novacinema").replace("NOVA CINEMA","Novacinema")
     .replace("NOVA","Nova").replace("SPORT","Sport").replace("CINEMA","Cinema");
   return r.replaceAll("(?i)(Novasports|Novacinema)(\\d)","$1 $2").trim();}
  if(up.startsWith("COSMOTE")){
   return up.replace("COSMOTE","Cosmote").replace("SPORT","Sport").replace("CINEMA","Cinema").trim();}
  if(up.contains("ΣΠΟΡ FM")||up.contains("SPORT FM"))return up.replace("SPORT FM","ΣΠΟΡ FM");
  return c;
 }
 // v7.71: no provider on badge - channel only
 // v4.7: live score + minute for broadcasts on the right panel,
 // matched from the Athletiko matches API (same source as the
 // Live σκορ widget) by team names.
 String normTeam(String x){
  String t=x.toLowerCase(new Locale("el"));
  t=t.replace("ά","α").replace("έ","ε").replace("ή","η").replace("ί","ι")
     .replace("ό","ο").replace("ύ","υ").replace("ώ","ω").replace("ϊ","ι").replace("ϋ","υ");
  t=t.replace("ς","σ");
  t=t.replaceAll("[^\\p{L}\\p{N} ]"," ").replaceAll("\\s+"," ").trim();
  return t;
 }
 boolean teamMatch(String bcTitle,String team){
  String a=normTeam(bcTitle),b=normTeam(team);
  if(b.length()<3)return false;
  if(a.contains(b))return true;
  // token hit: any team word (len>2) matching a title word,
  // prefix-tolerant for Greek variants (Κηφισιά/Κηφισια κ.λπ.)
  String[] tw=a.split(" ");
  for(String w:b.split(" ")){
   if(w.length()<=2)continue;
   for(String y:tw){
    if(y.equals(w))return true;
    int n=Math.min(5,Math.min(w.length(),y.length()));
    if(n>=4&&w.substring(0,n).equals(y.substring(0,n)))return true;
   }
  }
  return false;
 }
 String liveMinute(String st){
  if(st==null)return "";
  String x=st.trim();
  if(x.isEmpty()||x.equals("null"))return "";
  String low=x.toLowerCase(new Locale("el"));
  if(low.equals("ht")||low.contains("half")||low.contains("ημιχρ")||low.contains("ημίχρ"))return "Ημίχρονο";
  if(low.equals("ft")||low.contains("finished")||low.contains("τέλος")||low.contains("τελος"))return "Τελικό";
  java.util.regex.Matcher m=java.util.regex.Pattern.compile("(\\d{1,3})").matcher(x);
  if(m.find()){int mn=Integer.parseInt(m.group(1));
   if(mn>0&&mn<=130)return mn+"′";}
  if(x.length()<=14&&!looksLikeCode(x))return x;
  return "";
 }
 void attachLiveScores(List<BcItem> items){
  try{
   long now=System.currentTimeMillis();
   boolean anyLive=false;
   for(BcItem it:items)if(it.start<=now&&it.start+210L*60*1000>now)anyLive=true;
   if(!anyLive)return;
   JSONArray a=athletikoMatches(); // v4.8 correct widget API
   for(int i=0;i<a.length();i++){JSONObject m=a.getJSONObject(i);
    String home=nestedName(m,"home_team"),away=nestedName(m,"away_team");
    if(home.isEmpty()||away.isEmpty())continue;
    if(m.isNull("home_score")||m.isNull("away_score"))continue;
    String st=m.optString("match_status",m.optString("status",""));
    boolean live=isLiveStatus(st);
    String stLow=st.toLowerCase(new Locale("el"));
    boolean ended=stLow.contains("ended")||st.equalsIgnoreCase("aet")
      ||stLow.contains("closed")||stLow.contains("finished")||stLow.equals("ft");
    if(!live&&!ended)continue;
    String score=m.optInt("home_score")+"–"+m.optInt("away_score");
    String minute=live?matchClock(m):"Τελικό";
    for(BcItem it:items){
     if(it.start>now+15L*60*1000)continue;
     if(ended&&it.start<now-4L*3600*1000)continue; // final shown briefly
     if(teamMatch(it.title,home)&&teamMatch(it.title,away)){
      it.score=score;it.minute=minute;it.ended=ended;
     }
    }
   }
  }catch(Exception e){}
 }

 // v7.26 (user Mi Box photo 17/12 06:07): explicit programme
 // date headings win over sequence guessing. Only heading-like
 // lines count (markdown heading, exact weekday/date, or
 // weekday+date), never article text. Returns day offset from
 // Europe/Athens today, or Integer.MIN_VALUE for no heading.
 int bcHeadingOffset(String raw,Calendar base){
  if(raw==null)return Integer.MIN_VALUE;
  String s0=raw.trim();
  boolean heading=s0.startsWith("#");
  String s=cleanMd(s0.replaceFirst("^#+\\s*",""))
   .toLowerCase(new Locale("el")).replaceAll("\\s+"," ").trim();
  if(s.isEmpty()||s.length()>56)return Integer.MIN_VALUE;
  if(s.equals("σήμερα")||s.equals("σημερα"))return 0;
  if(s.equals("αύριο")||s.equals("αυριο"))return 1;
  String[][] days={{"κυριακή","κυριακη"},{"δευτέρα","δευτερα"},
   {"τρίτη","τριτη"},{"τετάρτη","τεταρτη"},{"πέμπτη","πεμπτη"},
   {"παρασκευή","παρασκευη"},{"σάββατο","σαββατο"}};
  int[] dayConst={Calendar.SUNDAY,Calendar.MONDAY,Calendar.TUESDAY,
   Calendar.WEDNESDAY,Calendar.THURSDAY,Calendar.FRIDAY,Calendar.SATURDAY};
  int weekday=-1;
  for(int i=0;i<days.length;i++)
   for(String dn:days[i])if(s.contains(dn))weekday=dayConst[i];
  int day=-1,month=-1,year=-1;
  java.util.regex.Matcher dm=java.util.regex.Pattern
   .compile("^(\\d{4})-(\\d{1,2})-(\\d{1,2})$").matcher(s);
  if(dm.matches()){year=Integer.parseInt(dm.group(1));
   month=Integer.parseInt(dm.group(2))-1;day=Integer.parseInt(dm.group(3));}
  if(day<0){
   dm=java.util.regex.Pattern
    .compile("(\\d{1,2})/(\\d{1,2})(?:/(\\d{2,4}))?").matcher(s);
   if(dm.find()&&(heading||weekday>=0
      ||s.matches("^\\d{1,2}/\\d{1,2}(/\\d{2,4})?$"))){
    day=Integer.parseInt(dm.group(1));
    month=Integer.parseInt(dm.group(2))-1;
    if(dm.group(3)!=null){year=Integer.parseInt(dm.group(3));
     if(year<100)year+=2000;}
   }
  }
  if(day<0){
   String[][] months={{"ιανουαρίου","ιανουαριου","ιανουάριος","ιανουαριος"},
    {"φεβρουαρίου","φεβρουαριου","φεβρουάριος","φεβρουαριος"},
    {"μαρτίου","μαρτιου","μάρτιος","μαρτιος"},
    {"απριλίου","απριλιου","απρίλιος","απριλιος"},
    {"μαΐου","μαιου","μάιος","μαιος"},
    {"ιουνίου","ιουνιου","ιούνιος","ιουνιος"},
    {"ιουλίου","ιουλιου","ιούλιος","ιουλιος"},
    {"αυγούστου","αυγουστου","αύγουστος","αυγουστος"},
    {"σεπτεμβρίου","σεπτεμβριου","σεπτέμβριος","σεπτεμβριος"},
    {"οκτωβρίου","οκτωβριου","οκτώβριος","οκτωβριος"},
    {"νοεμβρίου","νοεμβριου","νοέμβριος","νοεμβριος"},
    {"δεκεμβρίου","δεκεμβριου","δεκέμβριος","δεκεμβριος"}};
   for(int i=0;i<months.length&&day<0;i++)
    for(String mn:months[i]){
     dm=java.util.regex.Pattern
      .compile("(\\d{1,2})\\s+"+mn+"(?:\\s+(\\d{4}))?").matcher(s);
     if(dm.find()&&(heading||weekday>=0)){
      day=Integer.parseInt(dm.group(1));month=i;
      if(dm.group(2)!=null)year=Integer.parseInt(dm.group(2));
      break;
     }
    }
  }
  if(day>0&&month>=0&&month<12){
   Calendar cand=(Calendar)base.clone();
   cand.set(Calendar.YEAR,year>0?year:base.get(Calendar.YEAR));
   cand.set(Calendar.MONTH,month);cand.set(Calendar.DAY_OF_MONTH,day);
   cand.set(Calendar.HOUR_OF_DAY,0);cand.set(Calendar.MINUTE,0);
   cand.set(Calendar.SECOND,0);cand.set(Calendar.MILLISECOND,0);
   if(year<0){
    if(cand.getTimeInMillis()<base.getTimeInMillis()-180L*86400000L)
     cand.add(Calendar.YEAR,1);
    else if(cand.getTimeInMillis()>base.getTimeInMillis()+180L*86400000L)
     cand.add(Calendar.YEAR,-1);
   }
   int off=(int)Math.round((cand.getTimeInMillis()
    -base.getTimeInMillis())/86400000.0);
   return off>=-1&&off<=7?off:Integer.MIN_VALUE;
  }
  if(weekday>=0){
   boolean exact=false;
   for(String[] dn:days)for(String n:dn)
    if(s.equals(n)||(heading&&s.startsWith(n)))exact=true;
   if(!exact)return Integer.MIN_VALUE;
   int diff=(weekday-base.get(Calendar.DAY_OF_WEEK)+7)%7;
   if(diff>3)diff-=7;
   return diff;
  }
  return Integer.MIN_VALUE;
 }

 int bcNextDayOffset(int lastMin,int minutes,int dayOffset){
  // Only a large backwards jump across midnight starts the
  // next day. Early morning -> evening is the same day.
  return lastMin>=0&&lastMin-minutes>360?dayOffset+1:dayOffset;
 }
 // v7.26 one-time repair: a reminder saved from the v7.25
 // wrong-day row (+24h) is moved to the actual start when the
 // same teams/time now parse exactly one day earlier and no
 // exact-start match exists. New reminders already use the
 // corrected BcItem.start directly.
 void reconcileBcReminders(List<BcItem> items){
  try{
   if(sp==null||items==null||items.isEmpty()
     ||sp.getBoolean("reminders_bc26_migrated",false))return;
   String raw=sp.getString("reminders","");
   StringBuilder out=new StringBuilder();boolean changed=false;
   long now=System.currentTimeMillis();
   for(String ln:raw.split("\\n")){
    if(ln.trim().isEmpty())continue;
    String[] f=ln.split("\\t",-1);
    if(f.length>=4){
     try{
      long st=Long.parseLong(f[0]);int mins=Integer.parseInt(f[1]);
      BcItem exact=null,shifted=null;
      for(BcItem it:items){
       if(!bcTeams(it.title).equals(f[2]))continue;
       if(it.start==st)exact=it;
       long delta=st-it.start;
       if(delta>=23L*3600000L&&delta<=25L*3600000L)shifted=it;
      }
      if(exact==null&&shifted!=null&&shifted.start>now
        &&shifted.start-mins*60000L>now){
       cancelReminder(this,st,f[2]);
       st=shifted.start;f[0]=String.valueOf(st);changed=true;
       scheduleReminder(this,st,mins,f[2],f[3]);
      }
     }catch(Exception e){}
    }
    if(out.length()>0)out.append("\\n");
    out.append(String.join("\\t",f));
   }
   sp.edit().putString("reminders",out.toString())
    .putBoolean("reminders_bc26_migrated",true).apply();
  }catch(Exception e){}
 }

 // v7.60: direct Athletiko HTML parsing (no r.jina.ai middleman,
 // no matchmoney fallback). Converts the programme page into
 // normalised lines: heading / competition / HH:mm / teams /
 // ![Image: channel], which the parser below already understands.
 String bcHtmlLines(String html){
  if(html==null||html.isEmpty())return "";
  String t=html.replaceAll("(?is)<script.*?</script>"," ")
   .replaceAll("(?is)<style.*?</style>"," ");
  // v7.61: keep channel logo URL too: ![Image: ALT|SRC]
  java.util.regex.Matcher im=java.util.regex.Pattern.compile("(?is)<img[^>]*>").matcher(t);
  StringBuffer ib=new StringBuffer();
  while(im.find()){
   String tag=im.group();
   java.util.regex.Matcher am2=java.util.regex.Pattern.compile("(?is)alt=\"([^\"]*)\"").matcher(tag);
   if(!am2.find())am2=java.util.regex.Pattern.compile("(?is)alt='([^']*)'").matcher(tag);
   String alt=am2.find()?am2.group(1):"";
   java.util.regex.Matcher sm=java.util.regex.Pattern.compile("(?is)(?:data-src|src)=\"([^\"]*)\"").matcher(tag);
   if(!sm.find())sm=java.util.regex.Pattern.compile("(?is)(?:data-src|src)='([^']*)'").matcher(tag);
   String src=sm.find()?sm.group(1):"";
   if(src.startsWith("//"))src="https:"+src;
   else if(src.startsWith("/"))src="https://www.athletiko.gr"+src;
   im.appendReplacement(ib,java.util.regex.Matcher.quoteReplacement(
    alt.isEmpty()?" ":"\n![Image: "+alt+(src.isEmpty()?"":"|"+src)+"]\n"));
  }
  im.appendTail(ib);t=ib.toString();
  // v7.62: keep machine dates as headings (data-date/datetime)
  t=t.replaceAll("(?is)<[^>]*(?:data-date|datetime)=\"(\\d{4}-\\d{1,2}-\\d{1,2})[^\"]*\"[^>]*>","\n$1\n");
  t=t.replaceAll("(?i)</(div|p|li|tr|h[1-6]|span|a|td|section|article)>","\n");
  t=t.replaceAll("<[^>]+>"," ");
  t=t.replace("&nbsp;"," ").replace("&amp;","&").replace("&quot;","\"")
     .replace("&#39;","'").replace("&apos;","'")
     .replace("&lt;","<").replace("&gt;",">");
  java.util.regex.Matcher nm=java.util.regex.Pattern.compile("&#(\\d+);").matcher(t);
  StringBuffer nb=new StringBuffer();
  while(nm.find()){int code=Integer.parseInt(nm.group(1));
   nm.appendReplacement(nb,java.util.regex.Matcher.quoteReplacement(
    code>0&&code<0x10000?String.valueOf((char)code):" "));}
  nm.appendTail(nb);t=nb.toString();
  List<String> lines=new ArrayList<>();
  for(String raw:t.split("\\r?\\n")){
   String l=raw.replaceAll("\\s+"," ").trim();
   if(!l.isEmpty())lines.add(l);
  }
  StringBuilder out=new StringBuilder();
  java.util.regex.Pattern tp=java.util.regex.Pattern.compile("^([01]\\d|2[0-3]):[0-5]\\d$");
  java.util.regex.Pattern hp=java.util.regex.Pattern.compile(
   "^(Δευτέρα|Τρίτη|Τετάρτη|Πέμπτη|Παρασκευή|Σάββατο|Κυριακή)\\s+\\d{1,2}\\s+\\p{L}+$");
  for(int i=0;i<lines.size();i++){
   String l=lines.get(i);
   if(hp.matcher(l).matches()||l.equals("Σήμερα")||l.equals("Αύριο")
     ||l.matches("^\\d{4}-\\d{1,2}-\\d{1,2}$")
     ||l.matches("^(Δευτέρα|Τρίτη|Τετάρτη|Πέμπτη|Παρασκευή|Σάββατο|Κυριακή)$")
     ||l.matches("^\\d{1,2}\\s+\\p{L}+(\\s+\\d{4})?$")){
    out.append(l).append("\n");continue;
   }
   if(!tp.matcher(l).matches())continue;
   String comp="Αθλητική μετάδοση";
   if(i>0){String prev=lines.get(i-1);
    if(!prev.startsWith("![Image:")&&!tp.matcher(prev).matches()
      &&!hp.matcher(prev).matches())comp=prev;}
   String title=null,channel=null;
   if(i+2<lines.size()&&lines.get(i+2).startsWith("![Image:")){
    title=lines.get(i+1);channel=lines.get(i+2);
   }else if(i+3<lines.size()&&lines.get(i+3).startsWith("![Image:")){
    title=lines.get(i+1)+" – "+lines.get(i+2);channel=lines.get(i+3);
   }
   if(title==null||title.startsWith("![Image:"))continue;
   out.append(comp).append("\n").append(l).append("\n")
      .append(title).append("\n").append(channel).append("\n");
  }
  return out.toString();
 }

 // v7.63 broadcasts resilience. Device photo v7.62: panel said
 // source not answering while Athletiko answered from here
 // (200, ~528KB page, ~67KB gzipped, any UA). Exact TV cause
 // unknown (VPN/route/timeout possible; fetch() swallowed the
 // error) AND v7.62 changed the cache key, so the last good
 // list was orphaned and the panel had nothing to fall back
 // to. Fixes: permanent last-good cache migrated from ANY old
 // broadcastcache* key, never overwritten on failure; three
 // routes (direct gzip 15s, no-www Android-TV UA, r.jina.ai
 // markdown); plain diagnostics kept for the error line.
 String bcDiag="";
 String bcLastGood(){
  try{
   String g=sp.getString("broadcastcache_lastgood","");
   if(bcCacheable(g))return g;
   String best="";
   for(java.util.Map.Entry<String,?> e:sp.getAll().entrySet()){
    if(e.getKey().startsWith("broadcastcache")&&e.getValue() instanceof String){
     String v=(String)e.getValue();
     if(bcCacheable(v)&&v.length()>best.length())best=v;
    }
   }
   if(bcCacheable(best))sp.edit().putString("broadcastcache_lastgood",best).apply();
   return best;
  }catch(Exception e){return "";}
 }
 void bcSaveGood(String bc){
  try{if(bcCacheable(bc))sp.edit()
   .putString("broadcastcache_lastgood",bc)
   .putString("broadcastcache762",bc)
   .putLong("broadcastcache_at",System.currentTimeMillis()).apply();}
  catch(Exception e){}
 }
 String fetchBc(String url,String ua,String label){
  long t0=System.currentTimeMillis();
  try{
   HttpURLConnection c=(HttpURLConnection)new URL(url).openConnection();
   c.setConnectTimeout(15000);c.setReadTimeout(15000);
   c.setInstanceFollowRedirects(true);
   c.setRequestProperty("User-Agent",ua);
   c.setRequestProperty("Accept","text/html,application/xhtml+xml,*/*");
   c.setRequestProperty("Accept-Language","el-GR,el;q=0.9");
   c.setRequestProperty("Accept-Encoding","gzip");
   int code=c.getResponseCode();
   java.io.InputStream in=code>=400?c.getErrorStream():c.getInputStream();
   if(in==null){bcDiag+=label+":"+code+" ";return "";}
   if("gzip".equalsIgnoreCase(c.getContentEncoding()))
    in=new java.util.zip.GZIPInputStream(in);
   BufferedReader br=new BufferedReader(new InputStreamReader(in,"UTF-8"));
   StringBuilder sb=new StringBuilder();String l;
   while((l=br.readLine())!=null&&sb.length()<3000000)sb.append(l).append('\n');
   br.close();
   bcDiag+=label+":"+code+"/"+(sb.length()/1024)+"KB/"+((System.currentTimeMillis()-t0)/1000)+"s ";
   return code>=400?"":sb.toString();
  }catch(Exception e){
   bcDiag+=label+":"+e.getClass().getSimpleName()+" ";
   return "";
  }
 }
 boolean bcHasTimes(String md){
  return md!=null&&java.util.regex.Pattern.compile("(?m)^([01]\\d|2[0-3]):[0-5]\\d$").matcher(md).find();
 }
 String bcProgrammeLines(){
  bcDiag="";
  String md=bcHtmlLines(fetchBc("https://www.athletiko.gr/tvprogram",GN_UA,"απευθείας"));
  if(bcHasTimes(md))return md;
  md=bcHtmlLines(fetchBc("https://athletiko.gr/tvprogram/",
   "Mozilla/5.0 (Linux; Android 9; MiBOX4 Build/PI) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36","εφεδρική1"));
  if(bcHasTimes(md))return md;
  String raw=fetchBc("https://r.jina.ai/https://www.athletiko.gr/tvprogram",GN_UA,"εφεδρική2");
  if(!raw.isEmpty()){
   // markdown images ![alt](url) -> parser form ![Image: alt|url]
   String norm=raw.replaceAll("!\\[([^\\]]*)\\]\\(([^)]+)\\)","![Image: $1|$2]");
   md=bcHtmlLines(norm);
   if(bcHasTimes(md))return md;
   if(bcHasTimes(norm))return norm;
  }
  try{sp.edit().putString("bc_diag",bcDiag.trim()).apply();}catch(Exception e){}
  return "";
 }
 long lastBcFetch=0;String lastBcText=null;
 String broadcastsText(){
  if(lastBcText!=null&&System.currentTimeMillis()-lastBcFetch<5*60*1000)return lastBcText;
  String md=bcProgrammeLines();
  boolean sourceOk=java.util.regex.Pattern.compile("(?m)^([01]\\d|2[0-3]):[0-5]\\d$").matcher(md).find();
  List<BcItem> items=new ArrayList<>();
  try{
   List<String> lines=new ArrayList<>();
   for(String raw:md.split("\\r?\\n")){String t=raw.trim();if(!t.isEmpty())lines.add(t);}
   TimeZone tz=TimeZone.getTimeZone("Europe/Athens");
   Calendar base=Calendar.getInstance(tz);
   base.set(Calendar.HOUR_OF_DAY,0);base.set(Calendar.MINUTE,0);
   base.set(Calendar.SECOND,0);base.set(Calendar.MILLISECOND,0);
   int dayOffset=0;int lastMin=-1;boolean sawHeading=false,firstRow=true;
   java.util.regex.Pattern tp=java.util.regex.Pattern.compile("^([01]\\d|2[0-3]):([0-5]\\d)$");
   java.util.HashMap<String,BcItem> seen=new java.util.HashMap<>();
   String fav=team().toLowerCase(new Locale("el"));
   for(int i=0;i<lines.size();i++){
    int headingOffset=bcHeadingOffset(lines.get(i),base);
    if(headingOffset!=Integer.MIN_VALUE){
     dayOffset=headingOffset;lastMin=-1;sawHeading=true;continue;
    }
    java.util.regex.Matcher m=tp.matcher(lines.get(i));
    if(!m.matches())continue;
    int hour=Integer.parseInt(m.group(1)),min=Integer.parseInt(m.group(2));
    int minutes=hour*60+min;
    // v7.26 ROOT CAUSE: v7.25 also incremented the day when an
    // early-morning row (<06:00) was followed by an afternoon/
    // evening row (>=12:00). That is the SAME Athens day
    // (e.g. Thu 01:00 -> Thu 19:00), so Thursday evening was
    // labelled Friday. Only a large backwards jump across
    // midnight (e.g. 21:00 -> 01:00) starts the next day;
    // explicit date headings above override this inference.
    dayOffset=bcNextDayOffset(lastMin,minutes,dayOffset);
    lastMin=minutes;
    // v7.62: page spans several days (e.g. 25-27/12); +1 cap
    // dropped everything after tomorrow.
    if(dayOffset>3||dayOffset<-1)continue;
    if(firstRow){firstRow=false;
     // v7.62: no date heading and first row already over today
     // => programme starts tomorrow, shift a day.
     if(!sawHeading){
      Calendar fst=(Calendar)base.clone();
      fst.set(Calendar.HOUR_OF_DAY,hour);fst.set(Calendar.MINUTE,min);
      if(fst.getTimeInMillis()+150L*60*1000<=System.currentTimeMillis())dayOffset=1;
     }}
    String comp=i>0?cleanMd(lines.get(i-1)):"";
    String title=i+1<lines.size()?cleanMd(lines.get(i+1)).replaceAll("\\s{2,}"," \u2013 "):""; // v7.18 double-space -> dash
    if(title.length()<2)continue;
    String chLine=i+2<lines.size()?lines.get(i+2):"";
    String channel="";
    String channelLogo="";
    java.util.regex.Matcher am=java.util.regex.Pattern.compile("!\\[Image\\s*\\d*:\\s*([^\\]|]+)(?:\\|([^\\]]+))?\\]",java.util.regex.Pattern.CASE_INSENSITIVE).matcher(chLine);
    if(am.find()){channel=am.group(1).trim();if(am.group(2)!=null)channelLogo=am.group(2).trim();}
    else channel=cleanMd(chLine);
    if(channel.isEmpty()||channel.equals("—"))continue;
    Calendar st=(Calendar)base.clone();
    st.add(Calendar.DAY_OF_YEAR,dayOffset);
    st.set(Calendar.HOUR_OF_DAY,hour);st.set(Calendar.MINUTE,min);
    long start=st.getTimeInMillis();
    if(start+150L*60*1000<=System.currentTimeMillis())continue; // already over
    String key=start+"|"+bcTeams(title).toLowerCase(new Locale("el")).replace("\u2013","-").replace("\u2014","-");
    if(seen.containsKey(key)){BcItem ex=seen.get(key);
     if(!ex.channel.contains(channel))ex.channel=ex.channel+" / "+channel;
     if(ex.channelLogo.isEmpty())ex.channelLogo=channelLogo;
     continue;}
    BcItem it=new BcItem(start,comp.isEmpty()?"Αθλητική μετάδοση":comp,title,channel);it.channelLogo=channelLogo;
    it.sportIcon=bcSourceSportIcon(comp+" "+title);seen.put(key,it);
    String all=(comp+" "+title).toLowerCase(new Locale("el"));
    it.greek=isGreekTeamText(all);
    it.fav=!team().equals("Όλες")&&all.contains(fav.substring(0,Math.min(5,fav.length())));
    if(!bcSportOk(all))continue;
    if(!bcIsMatch(comp,title,channel))continue; // v7.17 matches only
    items.add(it);
   }
  }catch(Exception e){}
  if(items.isEmpty()){
   // v7.63: never blank - last good list wins over any failure
   // or empty parse, and is never overwritten by it.
   String cache=bcLastGood();
   if(bcCacheable(cache)){lastBcText=cache;lastBcFetch=System.currentTimeMillis();return cache;}
   bcList=new ArrayList<>();
   if(!sourceOk)return "Η πηγή μεταδόσεων δεν απαντάει τώρα\nΘα ξαναδοκιμάσουμε σε λίγο."
    +(bcDiag.trim().isEmpty()?"":"\n("+bcDiag.trim()+")");
   return "Δεν υπάρχουν μεταδόσεις τώρα\nΔείτε ξανά αργότερα.";
  }
  // v3.7: ALL upcoming broadcasts (incl. Magenta Sport and
  // ΣΠΟΡ FM TV), favourite team first, then Greek teams, then time.
  // Compact rows only: time · sport icon · channel · teams.
  attachLiveScores(items); // v4.8 live score+minute right panel
  // v7.16 (user): finished broadcasts are never shown
  items.removeIf(bi->!bcIsMatch(bi.comp,bi.title,bi.channel)||(bi.ended&&bi.start<System.currentTimeMillis()-4L*3600*1000)); // v7.61 final briefly
  if(items.isEmpty()){String cache=bcLastGood();
   if(bcCacheable(cache)){lastBcText=cache;lastBcFetch=System.currentTimeMillis();return cache;}
   bcList=new ArrayList<>();return "Δεν υπάρχουν μεταδόσεις τώρα\nΔείτε ξανά αργότερα.";}
  try{StringBuilder bt=new StringBuilder();for(BcItem bi:items)bt.append(bi.title).append("\n");sp.edit().putString("bctitles",bt.toString()).putLong("bctitles_at",System.currentTimeMillis()).apply();}catch(Exception e){}
  // v4.8 chronological: LIVE first (by start), then upcoming by
  // start time. Favourite/Greek only tie-break same start time
  // (was: 21:45 Greek before 19:30 foreign — wrong order).
  Collections.sort(items,(a,b)->{
   long now2=System.currentTimeMillis();
   int ag=a.ended?2:(a.start<=now2?0:1),bg=b.ended?2:(b.start<=now2?0:1);
   if(ag!=bg)return Integer.compare(ag,bg);
   if(a.fav!=b.fav)return a.fav?-1:1; // favourite first in its group
   if(a.start!=b.start)return Long.compare(a.start,b.start);
   if(a.greek!=b.greek)return a.greek?-1:1;
   return 0;});
  int max=Math.min(16,items.size());
  bcList=new ArrayList<>(items.subList(0,max));
  reconcileBcReminders(items);
  StringBuilder out=new StringBuilder();
  for(int i=0;i<max;i++){
   out.append(bcLine(items.get(i)));
   if(i<max-1)out.append("\n");
  }
  lastBcText=out.toString();lastBcFetch=System.currentTimeMillis();
  bcSaveGood(lastBcText);
  return lastBcText;
 }

 // v3.9: upcoming broadcasts are selectable; OK on a match sets a
 // notification reminder before start (15/30/60 min or at start).
 // Alarms survive reboot (BOOT_COMPLETED reschedules from prefs).
 // v5.0: live minute+score in amber bold BEFORE the teams, e.g.
 // 🔴 LIVE 21′ 2–0 ⚽ MAGENTA SPORT 1 · Κηφισιά – ΟΦΗ
 // \u0001..\u0002 markers in the plain text become a coloured span.
 CharSequence bcColored(String s){
  if(s==null)return "";
  SpannableStringBuilder o=new SpannableStringBuilder();
  boolean col=false;
  for(String part:s.split("(?=[\u0001\u0002])|(?<=[\u0001\u0002])")){
   if(part.equals("\u0001")){col=true;continue;}
   if(part.equals("\u0002")){col=false;continue;}
   int st=o.length();o.append(part);
   if(col&&part.length()>0){
    o.setSpan(new ForegroundColorSpan(Color.rgb(255,193,7)),st,o.length(),Spannable.SPAN_EXCLUSIVE_EXCLUSIVE);
    o.setSpan(new StyleSpan(android.graphics.Typeface.BOLD),st,o.length(),Spannable.SPAN_EXCLUSIVE_EXCLUSIVE);
   }
  }
  return o;
 }
 String bcPlain(String s){return s==null?"":s.replace("\u0001","").replace("\u0002","");}
 String bcLine(BcItem it){
  SimpleDateFormat tf=new SimpleDateFormat("HH:mm",new Locale("el","GR"));
  tf.setTimeZone(TimeZone.getTimeZone("Europe/Athens"));
  SimpleDateFormat df=new SimpleDateFormat("EEE",new Locale("el","GR"));
  df.setTimeZone(TimeZone.getTimeZone("Europe/Athens"));
  Calendar today=Calendar.getInstance(TimeZone.getTimeZone("Europe/Athens"));
  Calendar c=Calendar.getInstance(TimeZone.getTimeZone("Europe/Athens"));
  c.setTimeInMillis(it.start);
  boolean isToday=c.get(Calendar.DAY_OF_YEAR)==today.get(Calendar.DAY_OF_YEAR)
    &&c.get(Calendar.YEAR)==today.get(Calendar.YEAR);
  boolean live=it.start<=System.currentTimeMillis();
  String all=(it.comp+" "+it.title+" "+it.channel).toLowerCase(new Locale("el"));
  String teams=bcTeams(it.title);
  // v5.0: minute + score coloured, BEFORE channel/teams, e.g.
  // 🔴 LIVE 21′ 2–0 ⚽ MAGENTA SPORT 1 · Κηφισιά – ΟΦΗ
  String liveInfo="";
  if(live){
   if(it.minute!=null&&!it.minute.isEmpty())liveInfo+=it.minute;
   if(it.score!=null&&!it.score.isEmpty())liveInfo+=(liveInfo.isEmpty()?"":" ")+it.score;
  }
  String when;
  if(it.ended)when="Τελικό"+(it.score==null||it.score.isEmpty()?"":" \u0001"+it.score+"\u0002");
  else if(live)when="🔴 LIVE"+(liveInfo.isEmpty()?"":" \u0001"+liveInfo+"\u0002");
  else when=(isToday?"":df.format(new Date(it.start))+" ")+tf.format(new Date(it.start));
  // v7.61: channel first, then time/live, then teams
  String line=bcChannel(it.channel)+" · "+when+" · "
    +(it.sportIcon==null||it.sportIcon.isEmpty()?bcSportIcon(all):it.sportIcon)+" "+teams;
  if(it.fav)line+=" ★";
  return line;
 }
 String reminderKey(BcItem it){return it.start+"|"+bcTeams(it.title);}
 int reminderMins(BcItem it){
  for(String ln:sp.getString("reminders","").split("\n")){
   String[] f=ln.split("\t",-1);
   if(f.length>=2&&(f[0]+"|"+f[2]).equals(reminderKey(it))){
    try{return Integer.parseInt(f[1]);}catch(Exception e){}
   }
  }
  return -1;
 }
 void showBroadcasts(){
  if(bcList==null||bcList.isEmpty()){showText("Επόμενες αθλητικές μεταδόσεις",bcPlain(bcMatchesOnlyText(fullBroadcasts)));return;}
  Dialog d=glassDialog();
  LinearLayout root=panelRoot("Επόμενες αθλητικές μεταδόσεις","▲▼ ΕΠΙΛΟΓΗ ΑΓΩΝΑ · OK ΥΠΕΝΘΥΜΙΣΗ ΠΡΙΝ ΤΗΝ ΕΝΑΡΞΗ 🔔");
  ScrollView sv=new ScrollView(this);sv.setFillViewport(true);
  LinearLayout list=new LinearLayout(this);list.setOrientation(LinearLayout.VERTICAL);list.setPadding(2,8,2,8);
  List<View> selRows=new ArrayList<>();
  for(BcItem b:bcList){
   final BcItem it=b;
   LinearLayout rowItem=row();rowItem.setGravity(Gravity.CENTER_VERTICAL);rowItem.setPadding(22,16,22,16);
   View dot=new View(this);GradientDrawable dd=new GradientDrawable();dd.setShape(GradientDrawable.OVAL);
   dd.setColor(Color.rgb(52,211,153));
   LinearLayout.LayoutParams dp2=new LinearLayout.LayoutParams(9,9);dp2.setMargins(2,0,20,0);rowItem.addView(dot,dp2);dot.setBackground(dd);
   int rm=reminderMins(it);
   TextView x=tv("",21,false,panelFg());x.setText(bcColored(bcLine(it)+(rm>=0?"  🔔"+(rm==0?"":" -"+rm+"′"):"")));
   // v7.26: one line per match in the full list too; the
   // selected row marquee-scrolls instead of wrapping
   // (photo: «Κάουνας» wrapped to a second line).
   x.setMaxLines(2);x.setEllipsize(android.text.TextUtils.TruncateAt.END);x.setSelected(false); // v7.66 static
   rowItem.addView(x,new LinearLayout.LayoutParams(0,-2,1));
   TextView chev=tv("🔔",20,false,panelMuted());chev.setPadding(14,0,2,0);rowItem.addView(chev);
   Runnable bg=()->{GradientDrawable g=rowItem.isFocused()?(dark?grad(new int[]{alpha(darken(accent(),26),215),alpha(darken(accent(),74),200)},24):grad(new int[]{Color.argb(245,255,255,255),Color.argb(235,222,238,255)},24)):grad(new int[]{Color.argb(0,0,0,0),Color.argb(0,0,0,0)},24);
    g.setStroke(rowItem.isFocused()?2:0,Color.argb(225,255,255,255));rowItem.setBackground(g);};
   bg.run();
   rowItem.setFocusable(false);rowItem.setFocusableInTouchMode(false);
   rowItem.setOnFocusChangeListener((view,f)->{bg.run();
    view.animate().scaleX(f?1.012f:1f).scaleY(f?1.012f:1f).setDuration(180).start();
    if(f)view.post(()->{android.graphics.Rect r=new android.graphics.Rect(0,0,view.getWidth(),view.getHeight());view.requestRectangleOnScreen(r,false);});});
   rowItem.setOnClickListener(v->{d.dismiss();reminderMenu(it);});
   LinearLayout.LayoutParams rp2=new LinearLayout.LayoutParams(-1,-2);rp2.setMargins(0,3,0,3);list.addView(rowItem,rp2);
   View sep=new View(this);sep.setBackgroundColor(dark?Color.argb(34,255,255,255):Color.argb(38,20,60,110));
   list.addView(sep,new LinearLayout.LayoutParams(-1,1));
   selRows.add(rowItem);
  }
  sv.addView(list);root.addView(sv,new LinearLayout.LayoutParams(-1,0,1));
  LinearLayout foot=panelFooter(d,null);root.addView(foot);showPanelFull(d,root);
  attachSelectable(d,sv,selRows,foot,idx->{BcItem it=bcList.get(idx);d.dismiss();reminderMenu(it);});
 }
 void reminderMenu(BcItem it){
  if(it.start<=System.currentTimeMillis()){
   Toast.makeText(this,"Ο αγώνας έχει ήδη ξεκινήσει 🔴",Toast.LENGTH_LONG).show();return;}
  int cur=reminderMins(it);
  String[] opts=cur>=0
   ?new String[]{"🔔 15 λεπτά πριν","🔔 30 λεπτά πριν","🔔 60 λεπτά πριν","🔔 Στην έναρξη","✕ Αφαίρεση υπενθύμισης"}
   :new String[]{"🔔 15 λεπτά πριν","🔔 30 λεπτά πριν","🔔 60 λεπτά πριν","🔔 Στην έναρξη"};
  int[] mins={15,30,60,0};
  showList("Υπενθύμιση · "+bcPlain(bcLine(it)),opts,w->{
   if(cur>=0&&w==4){saveReminder(it,-1);
    Toast.makeText(this,"Η υπενθύμιση αφαιρέθηκε",Toast.LENGTH_SHORT).show();}
   else{saveReminder(it,mins[w]);
    Toast.makeText(this,"🔔 Υπενθύμιση "+(mins[w]==0?"στην έναρξη":mins[w]+" λεπτά πριν")+": "+bcTeams(it.title),Toast.LENGTH_LONG).show();}
  });
 }
 void saveReminder(BcItem it,int mins){
  if(Build.VERSION.SDK_INT>=33&&checkSelfPermission("android.permission.POST_NOTIFICATIONS")!=PackageManager.PERMISSION_GRANTED)
   requestPermissions(new String[]{"android.permission.POST_NOTIFICATIONS"},43);
  StringBuilder keep=new StringBuilder();
  for(String ln:sp.getString("reminders","").split("\n")){
   if(ln.trim().isEmpty())continue;
   String[] f=ln.split("\t",-1);
   if(f.length>=3&&(f[0]+"|"+f[2]).equals(reminderKey(it)))continue;
   keep.append(ln).append("\n");
  }
  if(mins>=0)keep.append(it.start).append("\t").append(mins).append("\t")
    .append(bcTeams(it.title).replace("\t"," ")).append("\t")
    .append(bcChannel(it.channel).replace("\t"," ")).append("\n");
  sp.edit().putString("reminders",keep.toString()).apply();
  if(mins>=0)scheduleReminder(this,it.start,mins,bcTeams(it.title),bcChannel(it.channel));
  else cancelReminder(this,it.start,bcTeams(it.title));
 }
 static PendingIntent reminderIntent(Context ctx,long start,int mins,String title,String channel){
  Intent i=new Intent(ctx,ReminderReceiver.class);
  i.setAction("gr.ellinikos.launcher.REMIND."+start+"."+title.hashCode());
  i.putExtra("start",start);i.putExtra("mins",mins);
  i.putExtra("title",title);i.putExtra("channel",channel);
  int flags=PendingIntent.FLAG_UPDATE_CURRENT;
  if(Build.VERSION.SDK_INT>=23)flags|=PendingIntent.FLAG_IMMUTABLE;
  return PendingIntent.getBroadcast(ctx,(int)(start/60000)+title.hashCode(),i,flags);
 }
 static void scheduleReminder(Context ctx,long start,int mins,String title,String channel){
  long when=start-mins*60000L;
  if(when<=System.currentTimeMillis())when=System.currentTimeMillis()+5000;
  AlarmManager am=(AlarmManager)ctx.getSystemService(Context.ALARM_SERVICE);
  if(am==null)return;
  PendingIntent pi=reminderIntent(ctx,start,mins,title,channel);
  try{
   if(Build.VERSION.SDK_INT>=23)am.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP,when,pi);
   else am.setExact(AlarmManager.RTC_WAKEUP,when,pi);
  }catch(Exception e){
   try{am.set(AlarmManager.RTC_WAKEUP,when,pi);}catch(Exception e2){}
  }
 }
 static void cancelReminder(Context ctx,long start,String title){
  AlarmManager am=(AlarmManager)ctx.getSystemService(Context.ALARM_SERVICE);
  if(am!=null)am.cancel(reminderIntent(ctx,start,0,title,""));
 }
 public static class ReminderReceiver extends BroadcastReceiver{
  public void onReceive(Context ctx,Intent i){
   if(Intent.ACTION_BOOT_COMPLETED.equals(i.getAction())){
    SharedPreferences sp=ctx.getSharedPreferences("gr",Context.MODE_PRIVATE);
    for(String ln:sp.getString("reminders","").split("\n")){
     String[] f=ln.split("\t",-1);
     if(f.length<4)continue;
     try{long st=Long.parseLong(f[0]);int mn=Integer.parseInt(f[1]);
      if(st>System.currentTimeMillis())scheduleReminder(ctx,st,mn,f[2],f[3]);
     }catch(Exception e){}
    }
    for(String ln:sp.getString("tvreminders","").split("\n")){
     String[] f=ln.split("\t",-1);
     if(f.length<3)continue;
     try{long st=Long.parseLong(f[0]);
      if(st>System.currentTimeMillis())scheduleTvReminder(ctx,st,f[1],f[2]);
     }catch(Exception e){}}
    if(((sp.getBoolean("goalalerts",false)||pillWanted(sp))&&canOverlay(ctx))||boubouOn(sp))startGoalService(ctx,false);
    return;
   }
   String title=i.getStringExtra("title");String channel=i.getStringExtra("channel");
   int mins=i.getIntExtra("mins",0);
   if(i.getBooleanExtra("center",false)){
    SharedPreferences sp2=ctx.getSharedPreferences("gr",Context.MODE_PRIVATE);
    StringBuilder keep=new StringBuilder();
    for(String ln:sp2.getString("tvreminders","").split("\n")){
     if(ln.trim().isEmpty())continue;
     String[] f=ln.split("\t",-1);
     if(f.length>=3&&f[1].equals(channel)&&f[2].equals(title)
      &&f[0].equals(String.valueOf(i.getLongExtra("start",0))))continue;
     keep.append(ln).append("\n");}
    sp2.edit().putString("tvreminders",keep.toString()).apply();
    if(canOverlay(ctx)){
     Intent svc=new Intent(ctx,GoalOverlayService.class);
     svc.putExtra("centerTitle","🔔 Ξεκινά σε 2 λεπτά");
     svc.putExtra("centerBody",(title==null?"":title)
      +(channel!=null&&!channel.isEmpty()?"\n📺 "+channel:""));
     try{
      if(Build.VERSION.SDK_INT>=26)ctx.startForegroundService(svc);
      else ctx.startService(svc);
      return;
     }catch(Exception e){}}}
   String head="Προσωπική υπενθύμιση".equals(channel)?"⏰ Υπενθύμιση":mins>0?"⏰ Ξεκινά σε "+mins+" λεπτά":"🔴 Ξεκινά τώρα";
   String body=(title==null?"Αθλητική μετάδοση":title)+(channel!=null&&!channel.isEmpty()?" · 📺 "+channel:"");
   NotificationManager nm=(NotificationManager)ctx.getSystemService(Context.NOTIFICATION_SERVICE);
   if(nm!=null){
    if(Build.VERSION.SDK_INT>=26){
     NotificationChannel ch=new NotificationChannel("matches","Υπενθυμίσεις αγώνων",NotificationManager.IMPORTANCE_HIGH);
     ch.setDescription("Ειδοποίηση πριν την έναρξη επιλεγμένου αγώνα");
     nm.createNotificationChannel(ch);
    }
    Intent open=new Intent(ctx,MainActivity.class);
    open.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK|Intent.FLAG_ACTIVITY_CLEAR_TOP);
    int flags=PendingIntent.FLAG_UPDATE_CURRENT;
    if(Build.VERSION.SDK_INT>=23)flags|=PendingIntent.FLAG_IMMUTABLE;
    PendingIntent pi=PendingIntent.getActivity(ctx,7,open,flags);
    Notification.Builder b=Build.VERSION.SDK_INT>=26
     ?new Notification.Builder(ctx,"matches"):new Notification.Builder(ctx);
    b.setSmallIcon(android.R.drawable.stat_notify_chat)
     .setContentTitle(head).setContentText(body)
     .setStyle(new Notification.BigTextStyle().bigText(body))
     .setContentIntent(pi).setAutoCancel(true)
     .setDefaults(Notification.DEFAULT_ALL);
    if(Build.VERSION.SDK_INT>=21)b.setCategory(Notification.CATEGORY_REMINDER).setVisibility(Notification.VISIBILITY_PUBLIC);
    nm.notify((int)(System.currentTimeMillis()/1000),b.build());
   }
   Toast.makeText(ctx,head+" · "+body,Toast.LENGTH_LONG).show();
  }
 }


 // ================= v7.40 TV GUIDE (Πρόγραμμα TV) =================
 // User 20/12: new add-on in the widget bar, present by default
 // on install. Big window: channel list (terrestrial ERT/Digea
 // by default) left, programme right; top filters day /
 // category / provider / reminders. Magenta/Nova channels only
 // when enabled in Settings (subscription). Today starts from
 // the programme playing now (LIVE + progress). OK on a show =
 // details; reminder 🔔 2 minutes before, centre overlay like
 // the goal windows (notification fallback without overlay
 // permission). Data: same public EPG ext.greektv.app already
 // used by the library (verified 20/12: 263 channels, ~7 days,
 // title+desc only, NO category field - category is derived
 // from channel + description keywords, never invented data).
 TextView wTvGuide=null;
 List<String[]> tgData=new ArrayList<>(),tgShown=new ArrayList<>(),tgChans=new ArrayList<>();
 List<Runnable> tgWaiters=new ArrayList<>();
 boolean tgLoading=false,tgLoaded=false; String tgError="";
 int tgDay=0,tgCat=0,tgProv=0,tgChanIdx=0,tgSel=0,tgZone=1,tgFIdx=0,tgLastZone=1,tgChipCount=12;
 int[] tgChipKinds=new int[0];
 Dialog tgDialog=null; LinearLayout tgChanList=null,tgProgList=null,tgFilterRow=null,tgFilterRow2=null;
 ScrollView tgChanSv=null,tgProgSv=null; TextView tgProgHead=null;
 String[] tgCats={"Όλες","Αθλητικά","Ταινίες","Ειδήσεις","Παιδικά","Σειρές","Ψυχαγωγία","Ντοκιμαντέρ","Μουσική","Άλλα"};
 String[] tgCatIcons={"🏷","⚽","🎬","📰","🧒","📺","🎭","🌍","🎵","✨"};
 // v7.49: ALL EPG channels in 6 groups. tgProv: 0=Όλα (enabled
 // groups), 1..6 = group filter. Defaults: Ελεύθερα on, rest off
 // (light); Magenta/Nova keep their old tg_magenta/tg_nova flags.
 String[] tgGrpKeys={"free","local","magenta","nova","cyprus","foreign"};
 String[] tgGrpLabels={"Ελεύθερα","Τοπικά","Magenta","Nova","Κύπρος","Ξένα"};
 String[] tgGrpIcons={"🆓","🏠","🟣","🔵","🏝","🌍"};
 volatile List<String[]> tgEpgChans=new ArrayList<>();
 volatile Map<String,List<String[]>> tgByChan=new HashMap<>();
 volatile Map<String,String> tgNameById=new HashMap<>();
 volatile int tgMaxDay=6;
 Map<String,String> tgNowCache=null; long tgNowCacheMin=-1; Object tgNowCacheSrc=null;
 List<LinearLayout> tgChanRows=new ArrayList<>(); List<TextView> tgChanNowViews=new ArrayList<>();
 String tgChanRowSig="";
 List<LinearLayout> tgProgRows=new ArrayList<>(); List<TextView> tgProgTitleViews=new ArrayList<>();
 String tgProgRowSig="";
 HorizontalScrollView tgFilterSv=null,tgFilterSv2=null; TextView tgSubView=null;
 static Map<String,String> tgPrettyMap=null,tgGroupMap=null;
 static Map<String,Integer> tgOrderMap=null;
 String[][] tgAllChans(){return new String[][]{
  {"ert1","ΕΡΤ1","free"},{"ert2","ΕΡΤ2","free"},{"ert3","ΕΡΤ3","free"},
  {"ertnews","ΕΡΤ News","free"},{"ertsports","ΕΡΤ Sports 1","free"},
  {"ertsports2","ΕΡΤ Sports 2","free"},{"ertsports3","ΕΡΤ Sports 3","free"},
  {"vouli","Βουλή","free"},{"mega","MEGA","free"},{"ant1","ANT1","free"},
  {"alpha","ALPHA","free"},{"skai","ΣΚΑΪ","free"},{"star","STAR","free"},
  {"open","OPEN","free"},{"madtv","MAD TV","free"},{"smile","Smile","free"},
  {"action24","Action 24","free"},{"bluesky","Blue Sky","free"},
  {"kontra","Kontra","free"},{"alert","Alert","free"},
  {"atticatv","Attica TV","free"},{"Naftemporikitv","Ναυτεμπορική TV","free"},
  {"onetv","One Channel","free"},
  {"magenta_cinema_1","Magenta Cinema 1","magenta"},
  {"magenta_cinema_2","Magenta Cinema 2","magenta"},
  {"magenta_cinema_3","Magenta Cinema 3","magenta"},
  {"Magenta Series 1","Magenta Series 1","magenta"},
  {"Magenta Series 2","Magenta Series 2","magenta"},
  {"Magenta History","Magenta History","magenta"},
  {"magenta_sport_start","Magenta Sport Start","magenta"},
  {"magenta_sport_1","Magenta Sport 1","magenta"},
  {"magenta_sport_2","Magenta Sport 2","magenta"},
  {"magenta_sport_3","Magenta Sport 3","magenta"},
  {"magenta_sport_4","Magenta Sport 4","magenta"},
  {"magenta_sport_5","Magenta Sport 5","magenta"},
  {"magenta_sport_6","Magenta Sport 6","magenta"},
  {"magenta_sport_7","Magenta Sport 7","magenta"},
  {"magenta_sport_8","Magenta Sport 8","magenta"},
  {"magenta_sport_9","Magenta Sport 9","magenta"},
  {"magenta_sport_4k","Magenta Sport 4K","magenta"},
  {"magenta_sport_highlights","Magenta Sport Highlights","magenta"},
  {"novacinema1","Novacinema 1","nova"},{"novacinema2","Novacinema 2","nova"},
  {"novacinema3","Novacinema 3","nova"},{"novacinema4","Novacinema 4","nova"},
  {"novalife","Novalife","nova"},
  {"novasportsstart","Novasports Start","nova"},
  {"novasportsprime","Novasports Prime","nova"},
  {"novasports1","Novasports 1","nova"},{"novasports2","Novasports 2","nova"},
  {"novasports3","Novasports 3","nova"},{"novasports4","Novasports 4","nova"},
  {"novasports5","Novasports 5","nova"},{"novasports6","Novasports 6","nova"},
  {"novasportspl","Novasports Premier League","nova"},
  {"novasportsnews","Novasports News","nova"},
  {"novasportsextra1","Novasports Extra 1","nova"},
  {"novasportsextra2","Novasports Extra 2","nova"},
  {"novasportsextra3","Novasports Extra 3","nova"}};}
 void tgInitMaps(){
  if(tgGroupMap!=null)return;
  tgGroupMap=new HashMap<>();tgPrettyMap=new HashMap<>();tgOrderMap=new HashMap<>();
  // v7.49 explicit classification of every channel id in the
  // 23/12 EPG (263 ids: free 34, local 76, magenta 34 incl.
  // Greek thematic pay channels, nova 23, cyprus 29, foreign 67
  // incl. Greek diaspora feeds). Unknown future ids fall back
  // to the rules in tgGroupOf.
  String[][] sets={
   {"free","action24,alert,alpha,ant1,atticatv,bluesky,ert1,ert2,ert3,ertnews,ertnews4,ertsports,ertsports2,ertsports3,ertsports4,ertsports5,ertworld,kontra,madtv,mega,meganews,Naftemporikitv,onetv,open,pronews,skai,smile,sportfmtv1,sportfmtv2,sportfmtv3,sportfmtv4,sportfmtv5,star,vouli"},
   {"local","4e,achaiachannel,aeolos,aigaiotv,alfa,alithiatv,anet,art,artpel,arttv,astratv,atlastv,axelwostv,axiontv,berginatv,besttv,capitaltv,centertv,corfutv,creta,deltatv,diktyo1,diktyotv,diontv,egnatia,enachannel,enake,epirustv1,epsilon,epsilonthess,etv,europeone,eurotv,extrachannel,flashtv,formediatv,gnomitv,hightv,ionian,iridatv,itv,kosmos,kostv,krhthtv,krititv1,lepanto,lychnos,lydiatv,mesogeiostv,neatvcrete,nexttv,notostv,orestiadatv,ort,osiosnikanor,patratv,patridatv,pellatv,rtpkentro,samiakitv,sitiatv,smileamth,starttv,super,syrostv1,tharri,thessaliatv,thlekriti,thrakinet,tileepiloges,topchannel,tv100,tvrodopi,vimatv,volcano,westchannel"},
   {"magenta","Ant1 Comedy,Ant1 Drama,Greek Cinema,IDJKids,INPlus,MAD GreekZ,MAD Viral HD,Magenta History,Magenta Series 1,Magenta Series 2,magenta_cinema_1,magenta_cinema_2,magenta_cinema_3,magenta_sport_1,magenta_sport_1_league,magenta_sport_2,magenta_sport_2_league,magenta_sport_3,magenta_sport_3_league,magenta_sport_4,magenta_sport_4_league,magenta_sport_4k,magenta_sport_5,magenta_sport_6,magenta_sport_7,magenta_sport_8,magenta_sport_9,magenta_sport_highlights,magenta_sport_start,NR1,PanikTV,risetv,smileplus,Village Cinema"},
   {"nova","novacinema1,novacinema2,novacinema3,novacinema4,novalife,novasports1,novasports1league,novasports2,novasports2league,novasports3,novasports4,novasports5,novasports6,novasportsextra1,novasportsextra2,novasportsextra3,novasportsextra4,novasportsnews,novasportspl,novasportsprime,novasportsstart,novastars,NovaSummer"},
   {"cyprus","alphacy,ant1cy,berginacy,cablenetsports1,cablenetsports2,cablenetsports3,cytavisionsports1,cytavisionsports2,cytavisionsports3,cytavisionsports4,cytavisionsports5,cytavisionsports6,cytavisionsports7,cytavisionsports8,cytavisionsportspremierleague,extracy,omega,omonoiatv,plus_sports_1,plus_sports_2,plus_sports_3,plustv,rik1,rik2,rikhd,riksat,sigma,smile tv cy,smiletvcy"},
   {"foreign","Al Jazeera,alphasataus,alphasatcanada,alphasatdubai,alphasatusa,AnimalPlanet,ant1pacific,ant1sat,BabyTV,bbc,BBC News,BBCEarth,Cartoon Network,Cartoonito,CNBC,CNN,Crime and Investigation,Discoverychannel,DiscoveryScience,Disney Channel,Disney Junior,ducktv,DW,E!,Epic Drama,Euronews Greek,Eurosport1,Eurosport2,eurovision,Extreme Sports,Fight Network,FoodNetwork,FTV,fx,fx Life,GINX eSports,HGTV,HistoryChannel,InvestigationDiscovery,Luxe TV,megacosmos,Motorvision Channel HD,Movies Best HD,mtv,mundial,MyZen TV,NatGeoWild,NationalGeographicChannel,Nautical Channel HD,nickelodeon,nickelodeonplus,Padel Time,Sky News,sportplusaus,sportplususa,starbe,starint,starke,Stingray CMusic,Stingray iConcerts,tcm,TLC,Travel Channel,trt,ViasatExplore,ViasatHistory,ViasatNature"}};
  for(String[] st:sets)for(String id:st[1].split(","))tgGroupMap.put(id,st[0]);
  for(String e:"4e=4Ε;achaiachannel=Achaia Channel;action24=Action 24;aeolos=Αίολος;aigaiotv=Αιγαίο TV;alert=Alert;alfa=Alfa TV;alithiatv=Αλήθεια TV;alpha=ALPHA;alphacy=Alpha Κύπρου;alphasataus=Alpha Sat Αυστραλίας;alphasatcanada=Alpha Sat Καναδά;alphasatdubai=Alpha Sat Ντουμπάι;alphasatusa=Alpha Sat Αμερικής;anet=A-Net;AnimalPlanet=Animal Planet;ant1=ANT1;Ant1 Comedy=ANT1 Comedy;Ant1 Drama=ANT1 Drama;ant1cy=ANT1 Κύπρου;ant1pacific=ANT1 Pacific;ant1sat=ANT1 Sat;art=ART;artpel=ART Πελοποννήσου;arttv=ART TV;astratv=Astra TV;atlastv=Atlas TV;atticatv=Attica TV;axelwostv=Αχελώος TV;axiontv=Άξιον TV;BabyTV=Baby TV;bbc=BBC;BBCEarth=BBC Earth;berginacy=Βεργίνα Κύπρου;berginatv=Βεργίνα TV;besttv=Best TV;bluesky=Blue Sky;cablenetsports1=Cablenet Sports 1;cablenetsports2=Cablenet Sports 2;cablenetsports3=Cablenet Sports 3;capitaltv=Capital TV;centertv=Center TV;corfutv=Corfu TV;creta=Creta TV;cytavisionsports1=Cytavision Sports 1;cytavisionsports2=Cytavision Sports 2;cytavisionsports3=Cytavision Sports 3;cytavisionsports4=Cytavision Sports 4;cytavisionsports5=Cytavision Sports 5;cytavisionsports6=Cytavision Sports 6;cytavisionsports7=Cytavision Sports 7;cytavisionsports8=Cytavision Sports 8;cytavisionsportspremierleague=Cytavision Sports Premier League;deltatv=Delta TV;diktyo1=Δίκτυο 1;diktyotv=Δίκτυο TV;diontv=Dion TV;Discoverychannel=Discovery Channel;DiscoveryScience=Discovery Science;ducktv=Duck TV;egnatia=Εγνατία TV;enachannel=Ena Channel;enake=Ena ΚΕ;epirustv1=Ήπειρος TV1;epsilon=Epsilon TV;epsilonthess=Epsilon Θεσσαλονίκης;ert1=ΕΡΤ1;ert2=ΕΡΤ2;ert3=ΕΡΤ3;ertnews=ΕΡΤ News;ertnews4=ΕΡΤ News 4;ertsports=ΕΡΤ Sports 1;ertsports2=ΕΡΤ Sports 2;ertsports3=ΕΡΤ Sports 3;ertsports4=ΕΡΤ Sports 4;ertsports5=ΕΡΤ Sports 5;ertworld=ΕΡΤ World;etv=ETV;europeone=Europe One;Eurosport1=Eurosport 1;Eurosport2=Eurosport 2;eurotv=Euro TV;eurovision=Eurovision;extrachannel=Extra Channel;extracy=Extra Κύπρου;flashtv=Flash TV;FoodNetwork=Food Network;formediatv=For Media TV;fx=FX;fx Life=FX Life;gnomitv=Γνώμη TV;hightv=High TV;HistoryChannel=History Channel;IDJKids=IDJ Kids;INPlus=IN Plus;InvestigationDiscovery=Investigation Discovery;ionian=Ionian TV;iridatv=Ίριδα TV;itv=ITV;kontra=Kontra;kosmos=Κόσμος TV;kostv=Kos TV;krhthtv=Κρήτη TV;krititv1=Kriti TV1;lepanto=Lepanto TV;lychnos=Λύχνος TV;lydiatv=Λυδία TV;MAD GreekZ=MAD GreekZ;MAD Viral HD=MAD Viral HD;madtv=MAD TV;magenta_cinema_1=Magenta Cinema 1;magenta_cinema_2=Magenta Cinema 2;magenta_cinema_3=Magenta Cinema 3;magenta_sport_1=Magenta Sport 1;magenta_sport_1_league=Magenta Sport 1 League;magenta_sport_2=Magenta Sport 2;magenta_sport_2_league=Magenta Sport 2 League;magenta_sport_3=Magenta Sport 3;magenta_sport_3_league=Magenta Sport 3 League;magenta_sport_4=Magenta Sport 4;magenta_sport_4_league=Magenta Sport 4 League;magenta_sport_4k=Magenta Sport 4K;magenta_sport_5=Magenta Sport 5;magenta_sport_6=Magenta Sport 6;magenta_sport_7=Magenta Sport 7;magenta_sport_8=Magenta Sport 8;magenta_sport_9=Magenta Sport 9;magenta_sport_highlights=Magenta Sport Highlights;magenta_sport_start=Magenta Sport Start;mega=MEGA;megacosmos=MEGA Cosmos;meganews=MEGA News;mesogeiostv=Μεσόγειος TV;mtv=MTV;mundial=Mundial;Naftemporikitv=Ναυτεμπορική TV;NatGeoWild=Nat Geo Wild;NationalGeographicChannel=National Geographic;neatvcrete=Νέα TV Κρήτης;nexttv=Next TV;nickelodeon=Nickelodeon;nickelodeonplus=Nickelodeon Plus;notostv=Notos TV;novacinema1=Novacinema 1;novacinema2=Novacinema 2;novacinema3=Novacinema 3;novacinema4=Novacinema 4;novalife=Novalife;novasports1=Novasports 1;novasports1league=Novasports 1 League;novasports2=Novasports 2;novasports2league=Novasports 2 League;novasports3=Novasports 3;novasports4=Novasports 4;novasports5=Novasports 5;novasports6=Novasports 6;novasportsextra1=Novasports Extra 1;novasportsextra2=Novasports Extra 2;novasportsextra3=Novasports Extra 3;novasportsextra4=Novasports Extra 4;novasportsnews=Novasports News;novasportspl=Novasports Premier League;novasportsprime=Novasports Prime;novasportsstart=Novasports Start;novastars=Nova Stars;NovaSummer=Nova Summer;NR1=NR1;omega=Omega Κύπρου;omonoiatv=Ομόνοια TV;onetv=One Channel;open=OPEN;orestiadatv=Ορεστιάδα TV;ort=ORT;osiosnikanor=Όσιος Νικάνωρ;PanikTV=Panik TV;patratv=Patra TV;patridatv=Πατρίδα TV;pellatv=Pella TV;plus_sports_1=Plus Sports 1;plus_sports_2=Plus Sports 2;plus_sports_3=Plus Sports 3;plustv=Plus TV Κύπρου;pronews=Pronews;rik1=ΡΙΚ1;rik2=ΡΙΚ2;rikhd=ΡΙΚ HD;riksat=ΡΙΚ Sat;risetv=Rise TV;rtpkentro=RTP Κέντρο;samiakitv=Σαμιακή TV;sigma=Sigma Κύπρου;sitiatv=Σητεία TV;skai=ΣΚΑΪ;smile=Smile;smile tv cy=Smile TV Κύπρου;smileamth=Smile ΑΜΘ;smileplus=Smile Plus;smiletvcy=Smile TV Κύπρου (2);sportfmtv1=Sport FM TV 1;sportfmtv2=Sport FM TV 2;sportfmtv3=Sport FM TV 3;sportfmtv4=Sport FM TV 4;sportfmtv5=Sport FM TV 5;sportplusaus=Sport Plus Αυστραλίας;sportplususa=Sport Plus Αμερικής;star=STAR;starbe=Star Βελγίου;starint=Star International;starke=Star Κεντρικής Ευρώπης;starttv=Start TV;super=Super TV;syrostv1=Syros TV1;tcm=TCM;tharri=Θάρρι TV;thessaliatv=Θεσσαλία TV;thlekriti=ΤηλεΚρήτη;thrakinet=Θράκη Net;tileepiloges=Τηλεπιλογές;topchannel=Top Channel;trt=TRT;tv100=TV100;tvrodopi=TV Ροδόπη;ViasatExplore=Viasat Explore;ViasatHistory=Viasat History;ViasatNature=Viasat Nature;vimatv=Βήμα TV;volcano=Volcano TV;vouli=Βουλή;westchannel=West Channel".split(";")){
   int eq=e.indexOf('=');if(eq>0)tgPrettyMap.put(e.substring(0,eq),e.substring(eq+1));}
  int oi=0;for(String[] c:tgAllChans())tgOrderMap.put(c[0],oi++);}
 String tgGroupOf(String id,String name){
  tgInitMaps();String g=tgGroupMap.get(id);if(g!=null)return g;
  String low=id.toLowerCase(Locale.ROOT);
  if(low.startsWith("magenta"))return "magenta";
  if(low.startsWith("nova"))return "nova";
  if(low.contains("cytavision")||low.contains("cablenet")
   ||low.endsWith("cy")||low.endsWith("cyprus"))return "cyprus";
  String n=(name==null||name.isEmpty())?id:name;
  for(int i=0;i<n.length();i++){char ch=n.charAt(i);
   if(ch>='Α'&&ch<='ω')return "local";}
  return "foreign";}
 int tgGrpIdx(String g){
  for(int i=0;i<tgGrpKeys.length;i++)if(tgGrpKeys[i].equals(g))return i;
  return 5;}
 // v7.75: only channels the user can actually watch.
 // Provider choice: none / magenta / nova / both (both kept
 // for installs that had Magenta+Nova on). ERT/Digea free
 // always; local/Cyprus/foreign/other-provider hidden even
 // if old group toggles were on. Default: free only.
 String tgProvider(){
  String v=sp.getString("tg_provider","");
  if(v.equals("none")||v.equals("magenta")||v.equals("nova")
   ||v.equals("both"))return v;
  boolean m=sp.getBoolean("tg_magenta",false);
  boolean n=sp.getBoolean("tg_nova",false);
  return m&&n?"both":m?"magenta":n?"nova":"none";}
 String tgProviderLabel(){
  String v=tgProvider();
  return v.equals("magenta")?"Magenta":v.equals("nova")?"Nova"
   :v.equals("both")?"Magenta + Nova":"Κανένας (μόνο ΕΡΤ/Digea)";}
 int tgProviderIdx(){
  String v=tgProvider();
  return v.equals("magenta")?1:v.equals("nova")?2:v.equals("both")?3:0;}
 void tgSetProvider(int idx){
  String v=idx==1?"magenta":idx==2?"nova":idx==3?"both":"none";
  sp.edit().putString("tg_provider",v)
   .putBoolean("tg_magenta",v.equals("magenta")||v.equals("both"))
   .putBoolean("tg_nova",v.equals("nova")||v.equals("both"))
   .putBoolean("tg_grp_free",true)
   .putBoolean("tg_grp_local",false)
   .putBoolean("tg_grp_cyprus",false)
   .putBoolean("tg_grp_foreign",false).apply();
  tgProv=0;tgChanIdx=0;tgSel=0;tgChanRowSig="";tgProgRowSig="";}
 boolean tgGroupOn(String g){
  if(g.equals("free"))return true;
  String v=tgProvider();
  if(g.equals("magenta"))return v.equals("magenta")||v.equals("both");
  if(g.equals("nova"))return v.equals("nova")||v.equals("both");
  return false;}
 void tgGroupsDialog(int start){
  tgEnsureLoad(null);
  int cur=tgProviderIdx();
  int[] cnt=new int[6];
  for(String[] c:tgEpgChans)cnt[tgGrpIdx(c[2])]++;
  String freeN=cnt[0]>0?" ("+cnt[0]+" κανάλια)":"";
  String magN=cnt[2]>0?" ("+cnt[2]+" κανάλια)":"";
  String novaN=cnt[3]>0?" ("+cnt[3]+" κανάλια)":"";
  String[] items={
   (cur==0?"✓ ":"")+"Κανένας — μόνο ΕΡΤ/Digea"+freeN,
   (cur==1?"✓ ":"")+"Magenta — ΕΡΤ/Digea + Magenta"+magN,
   (cur==2?"✓ ":"")+"Nova — ΕΡΤ/Digea + Nova"+novaN,
   (cur==3?"✓ ":"")+"Και οι δύο — ΕΡΤ/Digea + Magenta + Nova"};
  showListAt("📺 Πρόγραμμα TV — πάροχος",items,
   start>=0&&start<4?start:cur,w->{
   tgSetProvider(w);
   Toast.makeText(this,"Πάροχος: "+tgProviderLabel()
    +" · ΕΡΤ/Digea πάντα",Toast.LENGTH_LONG).show();
   tgGroupsDialog(w);
   if(tgDialog!=null)tgRender();});}
 String tgPretty(String id,String display){
  tgInitMaps();String p=tgPrettyMap.get(id);if(p!=null)return p;
  String n=(display==null||display.trim().isEmpty())?id:display.trim();
  if(n.contains(" ")||!n.equals(n.toLowerCase(Locale.ROOT)))return n;
  String s=n.replace('_',' ');
  if(s.endsWith("tv")&&s.length()>3)s=s.substring(0,s.length()-2)+" TV";
  s=s.replaceAll("([a-zA-Z])([0-9])","$1 $2");
  StringBuilder sb=new StringBuilder();
  for(String w:s.split(" ")){
   if(w.isEmpty())continue;if(sb.length()>0)sb.append(' ');
   if(w.equals("tv"))sb.append("TV");
   else if(w.equals("hd"))sb.append("HD");
   else sb.append(Character.toUpperCase(w.charAt(0))).append(w.substring(1));}
  return sb.toString();}
 List<String[]> tgCuratedChans(){
  List<String[]> out=new ArrayList<>();
  for(String[] c:tgAllChans())out.add(c);
  return out;}
 List<String[]> tgChannels(){
  tgInitMaps();
  List<String[]> src=tgEpgChans.isEmpty()?tgCuratedChans():tgEpgChans;
  List<String[]> out=new ArrayList<>();
  for(String[] c:src){
   if(!tgGroupOn(c[2]))continue;
   // v7.75 tgProv: 0=all visible, 1=free, 2=magenta, 3=nova
   if(tgProv==1&&!c[2].equals("free"))continue;
   if(tgProv==2&&!c[2].equals("magenta"))continue;
   if(tgProv==3&&!c[2].equals("nova"))continue;
   out.add(c);}
  Collections.sort(out,(a,b)->{
   int ga=tgGrpIdx(a[2]),gb=tgGrpIdx(b[2]);if(ga!=gb)return ga-gb;
   int oa=tgOrderMap.containsKey(a[0])?tgOrderMap.get(a[0]):1000;
   int ob=tgOrderMap.containsKey(b[0])?tgOrderMap.get(b[0]):1000;
   if(oa!=ob)return oa-ob;
   return a[1].toLowerCase(new Locale("el"))
    .compareTo(b[1].toLowerCase(new Locale("el")));});
  return out;}
 String tgChanName(String id){
  String n=tgNameById.get(id);if(n!=null)return n;
  for(String[] c:tgAllChans())if(c[0].equals(id))return c[1];
  return tgPretty(id,id);}
 int tgProvColor(String g){
  if(g.equals("magenta"))return Color.rgb(217,70,239);
  if(g.equals("nova"))return Color.rgb(56,150,248);
  if(g.equals("local"))return Color.rgb(251,191,36);
  if(g.equals("cyprus"))return Color.rgb(45,212,191);
  if(g.equals("foreign"))return Color.rgb(167,139,250);
  return Color.rgb(52,211,153);}
 String[] tgNowNext(String chanId,long now,boolean wantNext){
  List<String[]> l=tgByChan.get(chanId);
  if(l==null||l.isEmpty())return null;
  int lo=0,hi=l.size()-1,idx=-1;
  while(lo<=hi){int mid=(lo+hi)/2;
   long st=Long.parseLong(l.get(mid)[1]);
   if(st<=now){idx=mid;lo=mid+1;}else hi=mid-1;}
  if(!wantNext){
   if(idx>=0&&now<Long.parseLong(l.get(idx)[2]))return l.get(idx);
   return null;}
  int ni=idx+1;return ni<l.size()?l.get(ni):null;}
 Map<String,String> tgNowTitles(long now){
  long min=now/60000;
  if(tgNowCache!=null&&tgNowCacheMin==min&&tgNowCacheSrc==tgData)
   return tgNowCache;
  Map<String,String> m=new HashMap<>();
  for(String id:tgByChan.keySet()){
   String[] cur=tgNowNext(id,now,false);
   if(cur!=null)m.put(id,cur[3]);}
  tgNowCache=m;tgNowCacheMin=min;tgNowCacheSrc=tgData;return m;}
 String tgCatFromEpgTag(String raw){
  // v7.69: use the EPG <category> tag when the source gives
  // one; empty result = derive from channel/title/desc.
  if(raw==null||raw.trim().isEmpty())return "";
  String n=normText(raw);
  if(n.contains("sport")||n.contains("αθλητ"))return "Αθλητικά";
  if(n.contains("children")||n.contains("kids")||n.contains("παιδικ")
   ||n.contains("animation")||n.contains("cartoon"))return "Παιδικά";
  if(n.contains("movie")||n.contains("film")||n.contains("ταινι"))
   return "Ταινίες";
  if(n.contains("news")||n.contains("ειδησ")||n.contains("ενημερ"))
   return "Ειδήσεις";
  if(n.contains("documentary")||n.contains("ντοκιμαντερ"))
   return "Ντοκιμαντέρ";
  if(n.contains("music")||n.contains("μουσικ"))return "Μουσική";
  if(n.contains("series")||n.contains("σειρα")||n.contains("επεισοδ"))
   return "Σειρές";
  if(n.contains("entertainment")||n.contains("ψυχαγωγ")
   ||n.contains("show"))return "Ψυχαγωγία";
  return "";}
 String tgCatOf(String chan,String title,String desc){
  String c=chan.toLowerCase(Locale.ROOT);
  // channel-based first: thematic channels are unambiguous
  if(c.contains("kids")||c.contains("cartoon")||c.contains("baby")
   ||c.contains("duck")||c.contains("nickelodeon")
   ||c.contains("disney")||c.equals("smile")
   ||c.startsWith("smile"))return "Παιδικά";
  if(c.contains("sport")||c.contains("eurosport")||c.contains("fight")
   ||c.contains("padel")||c.contains("ginx")||c.contains("mundial")
   ||c.startsWith("ertsports"))return "Αθλητικά";
  if(c.contains("cinema")||c.equals("tcm")||c.contains("movies")
   ||c.contains("village"))return "Ταινίες";
  if(c.contains("series")||c.equals("fx")||c.startsWith("fx ")
   ||c.contains("epic drama")||c.contains("ant1 comedy")
   ||c.contains("ant1 drama")||c.contains("novastars"))return "Σειρές";
  if(c.contains("news")||c.equals("cnn")||c.equals("cnbc")
   ||c.equals("dw")||c.contains("al jazeera")||c.contains("euronews")
   ||c.equals("skai")||c.equals("action24")||c.equals("kontra")
   ||c.equals("alert")||c.equals("bluesky")||c.equals("pronews")
   ||c.contains("naftemporiki")||c.equals("vouli")
   ||c.contains("sky news"))return "Ειδήσεις";
  if(c.contains("mad")||c.equals("mtv")||c.contains("stingray")
   ||c.contains("panik")||c.equals("nr1"))return "Μουσική";
  if(c.contains("discovery")||c.contains("natgeo")
   ||c.contains("nationalgeographic")||c.contains("history")
   ||c.contains("animal")||c.contains("viasat")||c.contains("bbc")
   ||c.contains("travel")||c.contains("food")||c.equals("hgtv")
   ||c.equals("tlc")||c.contains("luxe")||c.contains("myzen")
   ||c.contains("nautical")||c.contains("motorvision")
   ||c.contains("crime")||c.contains("investigation"))
   return "Ντοκιμαντέρ";
  // title + start of description keywords (normalised Greek)
  String head=(desc==null?"":desc.substring(0,Math.min(220,desc.length())));
  String n=normText(title+" "+head);
  if(n.contains("παιδικ")||n.contains("κινουμεν")||n.contains("animation")
   ||n.contains("cartoon"))return "Παιδικά";
  if(n.contains("αθλητ")||n.contains("ποδοσφαιρ")||n.contains("μπασκετ")
   ||n.contains("βολε")||n.contains("τενισ")||n.contains("αγωνασ")
   ||n.contains("αγωνεσ")||n.contains("πρωταθλημα")||n.contains("κυπελλο")
   ||n.contains("ευρωλιγκα")||n.contains("euroleague")
   ||n.contains("champions league")||n.contains("super league")
   ||n.contains("grand prix")||n.contains("κολυμβ")||n.contains("στιβο"))
   return "Αθλητικά";
  if(n.contains("ντοκιμαντερ")||n.contains("documentary"))
   return "Ντοκιμαντέρ";
  if(n.contains("μουσικ")||n.contains("συναυλι")||n.contains("τραγουδ")
   ||n.contains("video clip"))return "Μουσική";
  if(n.contains("ειδησ")||n.contains("ενημερωτ")||n.contains("δελτιο")
   ||n.contains("επικαιροτητα")||n.contains("ρεπορταζ"))
   return "Ειδήσεις";
  if(n.contains("σειρα")||n.contains("επεισοδ"))return "Σειρές";
  if(n.contains("ταινι")||n.contains("κωμωδι")||n.contains("θριλερ")
   ||n.contains("περιπετει")||n.contains("ρομαντ")||n.contains("δραμα")
   ||n.contains("κινηματογραφ")||n.contains("western"))
   return "Ταινίες";
  if(n.contains("ψυχαγωγ")||n.contains("εκπομπ")||n.contains("μαγκαζινο")
   ||n.contains("reality")||n.contains("παιχνιδ")||n.contains("talk")
   ||n.contains("μαγειρικ"))return "Ψυχαγωγία";
  return "Άλλα";}
 String tgCatIcon(String cat){
  for(int i=0;i<tgCats.length;i++)if(tgCats[i].equals(cat))return tgCatIcons[i];
  return "✨";}
 String tgUnescape(String s){
  if(s==null)return "";
  s=s.replace("&lt;","<").replace("&gt;",">").replace("&quot;","\"")
     .replace("&apos;","'").replace("&#39;","'");
  java.util.regex.Matcher m=java.util.regex.Pattern
   .compile("&#(\\d+);").matcher(s);
  StringBuffer sb=new StringBuffer();
  while(m.find()){int cp=32;try{cp=Integer.parseInt(m.group(1));}catch(Exception e){}
   m.appendReplacement(sb,java.util.regex.Matcher.quoteReplacement(
    String.valueOf((char)cp)));}
  m.appendTail(sb);
  return sb.toString().replace("&amp;","&").trim();}
 long tgLastTry=0;
 long tgDayNum(long ms){
  Calendar c=Calendar.getInstance(TimeZone.getTimeZone("Europe/Athens"));
  c.setTimeInMillis(ms);
  int y=c.get(Calendar.YEAR),m=c.get(Calendar.MONTH)+1;
  int d=c.get(Calendar.DAY_OF_MONTH);
  int a=(14-m)/12,y2=y+4800-a,m2=m+12*a-3;
  return d+(153*m2+2)/5+365L*y2+y2/4-y2/100+y2/400-32045;}
 List<String[]> tgParseEpg(java.io.File cache)throws Exception{
  // v7.49: parse EVERY channel/programme in the EPG (263
  // channels, ~33k programmes on 23/12), index programmes by
  // channel once, truncate long descriptions for memory.
  // v7.44 truncated-cache acceptance in tgDownloadEpg kept.
  List<String[]> out=new ArrayList<>();
  List<String[]> chans=new ArrayList<>();Set<String> seenCh=new HashSet<>();
  SimpleDateFormat df=new SimpleDateFormat("yyyyMMddHHmmss Z",Locale.ROOT);
  long now=System.currentTimeMillis();
  long horizon=now+11L*24*3600*1000;
  BufferedReader br=new BufferedReader(new InputStreamReader(
   new java.io.FileInputStream(cache),"UTF-8"));
  String line,start="",stop="",chan="",title="",desc="",chanId="",catRaw="";
  boolean inP=false;
  java.util.regex.Pattern pp=java.util.regex.Pattern.compile(
   "start=\"([^\"]+)\"[^>]*stop=\"([^\"]+)\"[^>]*channel=\"([^\"]+)\"");
  java.util.regex.Pattern cp=java.util.regex.Pattern.compile(
   "<channel id=\"([^\"]+)\"");
  java.util.regex.Pattern dp=java.util.regex.Pattern.compile(
   "<display-name[^>]*>([^<]*)</display-name>");
  while((line=br.readLine())!=null){
   String t=line.trim();
   if(t.startsWith("<channel ")){
    java.util.regex.Matcher cm=cp.matcher(t);
    chanId=cm.find()?cm.group(1):"";
   }else if(!inP&&t.startsWith("<display-name")&&!chanId.isEmpty()){
    java.util.regex.Matcher dm=dp.matcher(t);
    String nm=dm.find()?tgUnescape(dm.group(1)):"";
    if(seenCh.add(chanId))
     chans.add(new String[]{chanId,tgPretty(chanId,nm),
      tgGroupOf(chanId,nm)});
   }else if(t.startsWith("<programme ")){
    inP=true;title="";desc="";catRaw="";
    java.util.regex.Matcher mm=pp.matcher(t);
    if(mm.find()){start=mm.group(1);stop=mm.group(2);chan=mm.group(3);}
    else{start="";stop="";chan="";}
   }else if(inP&&t.startsWith("<title")){
    title=tgUnescape(t.replaceAll("<[^>]+>",""));
   }else if(inP&&t.startsWith("<category")){
    String cv=tgUnescape(t.replaceAll("<[^>]+>",""));
    if(!cv.isEmpty())catRaw=(catRaw.isEmpty()?cv:catRaw+" "+cv);
   }else if(inP&&t.startsWith("<desc")){
    desc=tgUnescape(t.replaceAll("<[^>]+>","")).replace("\\n","\n");
    if(desc.length()>500)desc=desc.substring(0,500);
   }else if(inP&&t.startsWith("</programme>")){
    inP=false;
    if(chan.isEmpty()||title.isEmpty())continue;
    long st=0,sp2=0;
    try{st=df.parse(start).getTime();sp2=df.parse(stop).getTime();}
    catch(Exception e){continue;}
    if(sp2<=now-12L*3600*1000||st>horizon)continue;
    String rating="";
    java.util.regex.Matcher rm=java.util.regex.Pattern
     .compile("^\\[(K[^\\]]*)\\]\\s*").matcher(title);
    if(rm.find()){rating=rm.group(1);title=title.substring(rm.end());}
    if(title.isEmpty())continue;
    out.add(new String[]{chan,String.valueOf(st),String.valueOf(sp2),
     title,desc,tgCatFromEpgTag(catRaw).isEmpty()?tgCatOf(chan,title,desc):tgCatFromEpgTag(catRaw),rating});}}
  br.close();
  Collections.sort(out,(a,b)->Long.compare(
   Long.parseLong(a[1]),Long.parseLong(b[1])));
  Map<String,List<String[]>> by=new HashMap<>();
  for(String[] it:out){
   List<String[]> l=by.get(it[0]);
   if(l==null){l=new ArrayList<>();by.put(it[0],l);}
   l.add(it);}
  Map<String,String> names=new HashMap<>();
  for(String[] c:chans)names.put(c[0],c[1]);
  for(String[] c:tgAllChans())
   if(!names.containsKey(c[0]))names.put(c[0],c[1]);
  for(String id:by.keySet())if(!names.containsKey(id)){
   String nm=tgPretty(id,id);names.put(id,nm);
   chans.add(new String[]{id,nm,tgGroupOf(id,nm)});}
  long todayNum=tgDayNum(now);int maxDay=0;
  for(String[] it:out){
   long off=tgDayNum(Long.parseLong(it[1]))-todayNum;
   if(off>maxDay&&off<=9)maxDay=(int)off;}
  tgEpgChans=chans;tgByChan=by;tgNameById=names;
  tgMaxDay=Math.min(9,maxDay);
  tgNowCache=null;tgChanRowSig="";tgProgRowSig="";
  return out;}
 boolean tgDownloadEpg(java.io.File cache){
  for(int attempt=0;attempt<3;attempt++){
   try{
    HttpURLConnection cn=(HttpURLConnection)new URL(
     "https://ext.greektv.app/epg/epg.xml").openConnection();
    cn.setConnectTimeout(12000);cn.setReadTimeout(60000);
    cn.setRequestProperty("User-Agent","Mozilla/5.0 (Linux; Android)");
    cn.setRequestProperty("Accept-Encoding","identity");
    if(cn.getResponseCode()!=200){cn.disconnect();continue;}
    java.io.File tmp=new java.io.File(getCacheDir(),"epg744.tmp");
    InputStream in=cn.getInputStream();
    java.io.FileOutputStream fo=new java.io.FileOutputStream(tmp);
    byte[] buf=new byte[65536];int r;String tail="";
    while((r=in.read(buf))>0){fo.write(buf,0,r);
     tail=(tail+new String(buf,0,r,"UTF-8"));
     if(tail.length()>200)tail=tail.substring(tail.length()-200);}
    fo.close();in.close();cn.disconnect();
    // only accept a complete file: full EPG is ~15MB and ends </tv>
    if(tmp.length()>1000000&&tail.contains("</tv>")){
     cache.delete();if(tmp.renameTo(cache))return true;}
    tmp.delete();
   }catch(Exception e){}
   try{Thread.sleep(2000L*(attempt+1));}catch(Exception e){}}
  return false;}
 void tgEnsureLoad(Runnable done){
  if(tgLoaded&&!tgData.isEmpty()){if(done!=null)done.run();return;}
  if(done!=null)tgWaiters.add(done);
  if(tgLoading)return;
  if(System.currentTimeMillis()-tgLastTry<60000&&!tgError.isEmpty()){
   List<Runnable> ws=new ArrayList<>(tgWaiters);tgWaiters.clear();
   for(Runnable w:ws)try{w.run();}catch(Exception e){}return;}
  tgLoading=true;tgLastTry=System.currentTimeMillis();
  new Thread(()->{
   List<String[]> out=new ArrayList<>();String err="";
   try{
    java.io.File cache=new java.io.File(getCacheDir(),"epg744.xml");
    boolean fresh=cache.exists()&&cache.length()>1000000
     &&System.currentTimeMillis()-cache.lastModified()<6L*3600*1000;
    if(fresh){try{out=tgParseEpg(cache);}catch(Exception e){out=new ArrayList<>();}}
    if(out.isEmpty()){
     // stale/bad/empty cache: download fresh, parse again;
     // on download failure fall back to any stale cache
     if(tgDownloadEpg(cache))out=tgParseEpg(cache);
     else if(cache.exists()&&out.isEmpty())
      try{out=tgParseEpg(cache);}catch(Exception e){}}
    if(out.isEmpty()){cache.delete();err="Το πρόγραμμα ήρθε άδειο. Πατήστε ξανά σε λίγο.";}
   }catch(Exception e){err="Δεν φορτώθηκε το πρόγραμμα. Ελέγξτε το ίντερνετ.";}
   final List<String[]> fin=out;final String ferr=err;
   runOnUiThread(()->{
    tgData=fin;tgError=ferr;tgLoaded=!fin.isEmpty();tgLoading=false;
    if(tgDay>tgMaxDay)tgDay=tgMaxDay;
    List<Runnable> ws=new ArrayList<>(tgWaiters);tgWaiters.clear();
    for(Runnable w:ws)try{w.run();}catch(Exception e){}
    if(wTvGuide!=null)wTvGuide.setText(tgCardBody());});
  }).start();}
 String tgTime(long ms){
  SimpleDateFormat f=new SimpleDateFormat("HH:mm",new Locale("el","GR"));
  f.setTimeZone(TimeZone.getTimeZone("Europe/Athens"));
  return f.format(new Date(ms));}
 String tgDayLabel(int off){
  Calendar c=Calendar.getInstance(TimeZone.getTimeZone("Europe/Athens"));
  c.add(Calendar.DAY_OF_YEAR,off);
  if(off==0)return "Σήμερα";
  if(off==1)return "Αύριο";
  String[] d={"Κυρ","Δευ","Τρι","Τετ","Πεμ","Παρ","Σάβ"};
  return d[c.get(Calendar.DAY_OF_WEEK)-1]+" "
   +c.get(Calendar.DAY_OF_MONTH)+"/"+(c.get(Calendar.MONTH)+1);}
 List<String[]> tgReminders(){
  List<String[]> out=new ArrayList<>();long now=System.currentTimeMillis();
  StringBuilder keep=new StringBuilder();
  for(String ln:sp.getString("tvreminders","").split("\n")){
   if(ln.trim().isEmpty())continue;
   String[] f=ln.split("\t",-1);
   if(f.length<3)continue;
   long st=0;try{st=Long.parseLong(f[0]);}catch(Exception e){continue;}
   if(st<=now)continue;
   out.add(f);keep.append(ln).append("\n");}
  sp.edit().putString("tvreminders",keep.toString()).apply();
  Collections.sort(out,(a,b)->Long.compare(
   Long.parseLong(a[0]),Long.parseLong(b[0])));
  return out;}
 boolean tgHasReminder(String[] it){
  for(String[] f:tgReminders())
   if(f[0].equals(it[1])&&f[1].equals(tgChanName(it[0]))&&f[2].equals(it[3]))
    return true;
  return false;}
 String tgCardBody(){
  if(!tgLoaded){
   tgEnsureLoad(null);
   return "Κανάλια που μπορείτε να δείτε\n🔴 τώρα και μετά ›";}
  if(!tgError.isEmpty()&&tgData.isEmpty())return "📺 Πρόγραμμα\n"+tgError;
  String last=sp.getString("tg_lastchan","ert1");
  long now=System.currentTimeMillis();
  String[] cur=tgNowNext(last,now,false);
  String[] next=tgNowNext(last,now,true);
  StringBuilder sb=new StringBuilder();
  sb.append("📺 ").append(tgChanName(last));
  if(cur!=null)sb.append("\n🔴 ").append(cur[3]);
  if(next!=null)sb.append("\n⏭ ").append(tgTime(Long.parseLong(next[1])))
   .append(" ").append(next[3]);
  int rn=tgReminders().size();
  if(rn>0)sb.append("  🔔 ").append(rn);
  return sb.toString();}
 void showTvGuide(){
  tgDay=0;tgCat=0;tgProv=0;tgSel=0;tgZone=1;tgLastZone=1;tgFIdx=0;
  tgChans=tgChannels();
  String last=sp.getString("tg_lastchan","ert1");tgChanIdx=0;
  for(int i=0;i<tgChans.size();i++)
   if(tgChans.get(i)[0].equals(last))tgChanIdx=i;
  Dialog d=glassDialog();tgDialog=d;
  LinearLayout root=panelRootCompact();
  LinearLayout head=row();head.setGravity(Gravity.CENTER_VERTICAL);
  TextView t=tv("📺  Πρόγραμμα TV",26,true,panelFg());
  t.setTypeface(Typeface.create("sans-serif-medium",Typeface.BOLD));
  head.addView(t,new LinearLayout.LayoutParams(0,-2,1));
  tgSubView=tv("",14,false,panelMuted());
  head.addView(tgSubView);
  TextView x=tv("  ✕  ",20,true,panelMuted());x.setGravity(Gravity.CENTER);
  x.setOnClickListener(v->d.dismiss());head.addView(x);
  root.addView(head);
  // v7.74 categories visible on top, words only; second row
  // day + channel groups + reminders
  tgFilterSv=new HorizontalScrollView(this);
  tgFilterSv.setHorizontalScrollBarEnabled(false);
  tgFilterRow=row();tgFilterRow.setPadding(0,dp(8),0,dp(2));
  tgFilterSv.addView(tgFilterRow);
  root.addView(tgFilterSv);
  tgFilterSv2=new HorizontalScrollView(this);
  tgFilterSv2.setHorizontalScrollBarEnabled(false);
  tgFilterRow2=row();tgFilterRow2.setPadding(0,dp(2),0,dp(6));
  tgFilterSv2.addView(tgFilterRow2);
  root.addView(tgFilterSv2);
  tgChanRowSig="";tgProgRowSig="";
  tgChanRows.clear();tgProgRows.clear();
  LinearLayout body=row();body.setGravity(Gravity.TOP);
  LinearLayout left=new LinearLayout(this);
  left.setOrientation(LinearLayout.VERTICAL);
  TextView lh=tv("ΚΑΝΑΛΙΑ",12,true,panelMuted());lh.setLetterSpacing(0.16f);
  lh.setPadding(dp(6),0,0,dp(4));left.addView(lh);
  tgChanSv=new ScrollView(this);tgChanSv.setFillViewport(true);
  tgChanSv.setVerticalScrollBarEnabled(false);
  tgChanList=new LinearLayout(this);tgChanList.setOrientation(LinearLayout.VERTICAL);
  tgChanSv.addView(tgChanList);
  left.addView(tgChanSv,new LinearLayout.LayoutParams(-1,0,1));
  body.addView(left,new LinearLayout.LayoutParams(dp(238),-1));
  View vrule=new View(this);
  vrule.setBackgroundColor(dark?Color.argb(46,255,255,255):Color.argb(46,20,60,110));
  LinearLayout.LayoutParams vr=new LinearLayout.LayoutParams(1,-1);
  vr.setMargins(dp(10),0,dp(10),0);body.addView(vrule,vr);
  LinearLayout right=new LinearLayout(this);
  right.setOrientation(LinearLayout.VERTICAL);
  tgProgHead=tv("",15,true,panelFg());tgProgHead.setPadding(dp(6),0,0,dp(4));
  right.addView(tgProgHead);
  tgProgSv=new ScrollView(this);tgProgSv.setFillViewport(true);
  tgProgSv.setVerticalScrollBarEnabled(false);
  tgProgList=new LinearLayout(this);tgProgList.setOrientation(LinearLayout.VERTICAL);
  tgProgSv.addView(tgProgList);
  right.addView(tgProgSv,new LinearLayout.LayoutParams(-1,0,1));
  body.addView(right,new LinearLayout.LayoutParams(0,-1,1));
  root.addView(body,new LinearLayout.LayoutParams(-1,0,1));
  TextView hint=tv("◀ φίλτρα / κανάλια   ·   ▶ πρόγραμμα / φίλτρα   ·   ▲ ▼ επιλογή   ·   OK λεπτομέρειες + 🔔   ·   Πίσω βήμα πίσω",
   13,false,panelMuted());
  hint.setGravity(Gravity.CENTER);hint.setPadding(0,dp(8),0,0);
  root.addView(hint);
  d.setOnDismissListener(dg->{if(tgDialog==d)tgDialog=null;
   if(wTvGuide!=null)wTvGuide.setText(tgCardBody());});
  final boolean[] okFresh={false};final boolean[] longFired={false};
  // v7.41 navigation graph (user: «όταν είσαι στα κανάλια δεν
  // σε πάει μετά επάνω»): filters(0) <-> channels(1) <->
  // programme(2). ◀ channels->filters from ANY row, ▶
  // programme->filters, ▼ filters->last list used, Back steps
  // back one zone before closing, chips wrap, Page/Channel
  // keys jump 8 rows in either list.
  d.setOnKeyListener((dlg,code,ev)->{
   if(ev.getAction()==KeyEvent.ACTION_DOWN)pokeSaver();
   boolean down=ev.getAction()==KeyEvent.ACTION_DOWN;
   if(code==KeyEvent.KEYCODE_BACK){
    if(down){
     if(tgZone==2){tgZone=1;tgRender();}
     else if(tgZone==1){tgLastZone=1;tgZone=0;tgRender();}
     else d.dismiss();}
    return true;}
   if(code==KeyEvent.KEYCODE_DPAD_CENTER||code==KeyEvent.KEYCODE_ENTER
    ||code==KeyEvent.KEYCODE_NUMPAD_ENTER){
    if(down&&ev.getRepeatCount()==0){okFresh[0]=true;longFired[0]=false;}
    if(down&&ev.getRepeatCount()>0&&okFresh[0]&&!longFired[0]
     &&tgZone==2&&tgSel<tgShown.size()){
     longFired[0]=true;tgToggleReminder(tgShown.get(tgSel));tgRender();}
    if(ev.getAction()==KeyEvent.ACTION_UP&&okFresh[0]){
     okFresh[0]=false;
     if(!longFired[0]){
      if(tgZone==0)tgFilterClick(tgFIdx);
      else if(tgZone==1){tgZone=2;tgLastZone=2;tgRender();}
      else if(tgSel<tgShown.size())tgDetails(tgShown.get(tgSel));}}
    return true;}
   if(!down)return true;
   if(code==KeyEvent.KEYCODE_DPAD_LEFT){
    if(tgZone==0)tgFIdx=(tgFIdx+tgChipCount-1)%tgChipCount;
    else if(tgZone==1){tgLastZone=1;tgZone=0;}
    else tgZone=1;
    tgRender();return true;}
   if(code==KeyEvent.KEYCODE_DPAD_RIGHT){
    if(tgZone==0)tgFIdx=(tgFIdx+1)%tgChipCount;
    else if(tgZone==1){tgZone=2;tgLastZone=2;}
    else {tgLastZone=2;tgZone=0;}
    tgRender();return true;}
   if(code==KeyEvent.KEYCODE_DPAD_UP){
    if(tgZone==0){if(tgFIdx>=7)tgFIdx=Math.min(6,tgFIdx-7);}
    else if(tgZone==1){
     if(tgChanIdx>0){tgChanIdx--;tgSel=0;tgSaveChan();}
     else {tgLastZone=1;tgZone=0;}}
    else if(tgZone==2){
     if(tgSel>0)tgSel--;else {tgLastZone=2;tgZone=0;}}
    tgRender();return true;}
   if(code==KeyEvent.KEYCODE_DPAD_DOWN){
    if(tgZone==0){if(tgFIdx<7)tgFIdx=Math.min(tgChipCount-1,tgFIdx+7);else tgZone=tgLastZone;}
    else if(tgZone==1){
     if(tgChanIdx<tgChans.size()-1){tgChanIdx++;tgSel=0;tgSaveChan();}}
    else if(tgZone==2)tgSel=Math.min(Math.max(0,tgShown.size()-1),tgSel+1);
    tgRender();return true;}
   if(code==KeyEvent.KEYCODE_PAGE_UP||code==KeyEvent.KEYCODE_CHANNEL_UP){
    if(tgZone==1){tgChanIdx=Math.max(0,tgChanIdx-8);tgSel=0;tgSaveChan();}
    else if(tgZone==2)tgSel=Math.max(0,tgSel-8);
    tgRender();return true;}
   if(code==KeyEvent.KEYCODE_PAGE_DOWN||code==KeyEvent.KEYCODE_CHANNEL_DOWN){
    if(tgZone==1){tgChanIdx=Math.min(Math.max(0,tgChans.size()-1),
     tgChanIdx+8);tgSel=0;tgSaveChan();}
    else if(tgZone==2)tgSel=Math.min(Math.max(0,tgShown.size()-1),tgSel+8);
    tgRender();return true;}
   return false;});
  showPanelBig(d,root);
  tgRender();
  tgEnsureLoad(()->{if(tgDialog==d)tgRender();});}
 void tgSaveChan(){
  if(tgChanIdx<tgChans.size())
   sp.edit().putString("tg_lastchan",tgChans.get(tgChanIdx)[0]).apply();}
 TextView tgChip(String label,boolean cursor,boolean active){
  return tgChip(label,cursor,active,true);}
 TextView tgChip(String label,boolean cursor,boolean active,boolean check){
  TextView c=tv((active&&check?"✓ ":"")+label,14,true,
   cursor?Color.WHITE:active?Color.rgb(165,243,252):panelFg());
  c.setGravity(Gravity.CENTER);c.setSingleLine(true);
  c.setPadding(dp(9),dp(8),dp(9),dp(8));
  // v7.75 gentle focus: dark fill + soft outline, never a
  // bright accent/yellow fill that hurts the eyes
  GradientDrawable g=grad(new int[]{
   cursor?Color.argb(215,34,62,102)
    :active?Color.argb(205,14,116,144):Color.argb(110,52,84,140),
   cursor?Color.argb(205,20,42,76)
    :active?Color.argb(195,8,74,110):Color.argb(95,24,48,92)},22);
  g.setStroke(cursor?2:active?2:1,
   cursor?alpha(lighten(accent(),30),220)
    :active?Color.rgb(103,232,249)
    :Color.argb(90,255,255,255));
  c.setScaleX(cursor?1.03f:1f);c.setScaleY(cursor?1.03f:1f);
  c.setBackground(g);
  LinearLayout.LayoutParams p=new LinearLayout.LayoutParams(-2,-2);
  p.setMargins(dp(4),0,dp(4),0);c.setLayoutParams(p);
  return c;}
 void tgPaintChanRow(int i){
  LinearLayout r=tgChanRows.get(i);
  boolean selCh=i==tgChanIdx,cursor=tgZone==1&&selCh;
  GradientDrawable g=grad(new int[]{
   cursor?Color.argb(190,34,62,102)
    :selCh?Color.argb(105,30,80,150):Color.argb(0,0,0,0),
   cursor?Color.argb(180,20,42,76)
    :selCh?Color.argb(90,16,48,96):Color.argb(0,0,0,0)},16);
  g.setStroke(cursor?2:selCh?1:0,
   cursor?alpha(lighten(accent(),30),220)
    :Color.argb(110,255,255,255));
  r.setBackground(g);
  r.setScaleX(cursor?1.01f:1f);r.setScaleY(cursor?1.01f:1f);}
 void tgPaintProgRow(int i){
  LinearLayout r=tgProgRows.get(i);
  boolean cursor=tgZone==2&&i==tgSel,selRow=i==tgSel;
  GradientDrawable g=grad(new int[]{
   cursor?Color.argb(190,34,62,102)
    :selRow?Color.argb(95,30,80,150):Color.argb(0,0,0,0),
   cursor?Color.argb(180,20,42,76)
    :selRow?Color.argb(80,16,48,96):Color.argb(0,0,0,0)},16);
  g.setStroke(cursor?2:selRow?1:0,
   cursor?alpha(lighten(accent(),30),220)
    :Color.argb(100,255,255,255));
  r.setBackground(g);
  r.setScaleX(cursor?1.008f:1f);r.setScaleY(cursor?1.008f:1f);
  if(i<tgProgTitleViews.size())
   tgProgTitleViews.get(i).setSelected(cursor);}

 // v7.69 category helpers: counts + channel filter for the
 // selected day, over the enabled/group-filtered channels.
 long[] tgDayWindow(int dayOff){
  Calendar dc=Calendar.getInstance(TimeZone.getTimeZone("Europe/Athens"));
  dc.set(Calendar.HOUR_OF_DAY,0);dc.set(Calendar.MINUTE,0);
  dc.set(Calendar.SECOND,0);dc.set(Calendar.MILLISECOND,0);
  dc.add(Calendar.DAY_OF_YEAR,dayOff);
  long st=dc.getTimeInMillis();dc.add(Calendar.DAY_OF_YEAR,1);
  return new long[]{st,dc.getTimeInMillis()};}
 boolean tgProgInDay(String[] it,int dayOff,long now){
  long[] w=tgDayWindow(dayOff);
  long st=Long.parseLong(it[1]),en=Long.parseLong(it[2]);
  if(dayOff==0&&en<=now)return false;
  return (st>=w[0]&&st<w[1])||(dayOff==0&&st<=now&&now<en);}
 int[] tgCatCounts(){
  int[] counts=new int[tgCats.length];
  if(!tgLoaded)return counts;
  long now=System.currentTimeMillis();
  for(String[] ch:tgChannels()){
   List<String[]> l=tgByChan.get(ch[0]);if(l==null)continue;
   for(String[] it:l){
    if(!tgProgInDay(it,tgDay,now))continue;
    counts[0]++;
    for(int i=1;i<tgCats.length;i++)
     if(it[5].equals(tgCats[i])){counts[i]++;break;}}}
  return counts;}
 boolean tgChanHasCat(String chanId,String cat){
  List<String[]> l=tgByChan.get(chanId);if(l==null)return false;
  long now=System.currentTimeMillis();
  for(String[] it:l)
   if(it[5].equals(cat)&&tgProgInDay(it,tgDay,now))return true;
  return false;}
 void tgRender(){
  if(tgDialog==null||tgFilterRow==null)return;
  if(tgDay>tgMaxDay)tgDay=tgMaxDay;
  String prevChan=(tgChanIdx>=0&&tgChanIdx<tgChans.size())
   ?tgChans.get(tgChanIdx)[0]:"";
  tgChans=tgChannels();
  // v7.69: with a category picked, only channels that actually
  // have that category on the selected day stay in the list
  if(tgCat>0&&tgLoaded){
   List<String[]> fc=new ArrayList<>();
   for(String[] ch:tgChans)
    if(tgChanHasCat(ch[0],tgCats[tgCat]))fc.add(ch);
   tgChans=fc;}
  tgChanIdx=0;
  for(int i=0;i<tgChans.size();i++)
   if(tgChans.get(i)[0].equals(prevChan)){tgChanIdx=i;break;}
  if(tgChanIdx>=tgChans.size())tgChanIdx=Math.max(0,tgChans.size()-1);
  if(tgSubView!=null){
   StringBuilder sb=new StringBuilder("Ελεύθερα (ΕΡΤ/Digea)");
   if(tgGroupOn("magenta"))sb.append(" · Magenta");
   if(tgGroupOn("nova"))sb.append(" · Nova");
   if(!tgEpgChans.isEmpty())
    sb.append("  ·  ").append(tgChans.size()).append(" κανάλια");
   tgSubView.setText(sb.toString());}
  // v7.75 chips: 0-6 categories (words only), 7 day, 8 Όλα,
  // 9 Ελεύθερα, then Magenta/Nova only if that provider is
  // chosen, then Πάροχος choice, reminders last. Local/
  // Cyprus/foreign chips gone - those channels stay hidden.
  // tgChipKinds: 0 cat,1 day,2 all,3 free,4 magenta,5 nova,
  // 6 provider,7 reminders
  java.util.List<String> labL=new java.util.ArrayList<>();
  java.util.List<Boolean> actL=new java.util.ArrayList<>();
  java.util.List<Integer> kindL=new java.util.ArrayList<>();
  for(int i=0;i<7;i++){labL.add(tgCats[i]);actL.add(tgCat==i);kindL.add(0);}
  labL.add("📅 "+tgDayLabel(tgDay));actL.add(tgDay>0);kindL.add(1);
  labL.add("Όλα");actL.add(tgProv==0);kindL.add(2);
  labL.add("Ελεύθερα");actL.add(tgProv==1);kindL.add(3);
  if(tgGroupOn("magenta")){labL.add("Magenta");actL.add(tgProv==2);kindL.add(4);}
  if(tgGroupOn("nova")){labL.add("Nova");actL.add(tgProv==3);kindL.add(5);}
  labL.add("Πάροχος: "+tgProviderLabel());actL.add(false);kindL.add(6);
  labL.add("🔔 "+tgReminders().size());actL.add(false);kindL.add(7);
  String[] labels=labL.toArray(new String[0]);
  boolean[] chipActive=new boolean[labels.length];
  tgChipKinds=new int[labels.length];
  for(int i=0;i<labels.length;i++){
   chipActive[i]=actL.get(i);tgChipKinds[i]=kindL.get(i);}
  tgChipCount=labels.length;
  if(tgFIdx>=labels.length)tgFIdx=0;
  tgFilterRow.removeAllViews();
  if(tgFilterRow2!=null)tgFilterRow2.removeAllViews();
  for(int i=0;i<labels.length;i++){
   final int fi=i;
   TextView chip=tgChip(labels[i],tgZone==0&&tgFIdx==i,chipActive[i],i>=7);
   chip.setOnClickListener(v->{tgZone=0;tgFIdx=fi;tgFilterClick(fi);});
   if(i<7||tgFilterRow2==null)tgFilterRow.addView(chip);
   else tgFilterRow2.addView(chip);}
  if(tgZone==0){
   HorizontalScrollView sv=tgFIdx<7?tgFilterSv:tgFilterSv2;
   LinearLayout rw=tgFIdx<7?tgFilterRow:tgFilterRow2;
   int ci=tgFIdx<7?tgFIdx:tgFIdx-7;
   if(sv!=null&&rw!=null)sv.post(()->{
    if(ci<rw.getChildCount()){
     View v=rw.getChildAt(ci);
     sv.smoothScrollTo(Math.max(0,v.getLeft()-dp(40)),0);}});}
  long now=System.currentTimeMillis();
  Map<String,String> nowTitles=tgLoaded?tgNowTitles(now)
   :Collections.<String,String>emptyMap();
  // channel rows are cached: rebuilt only when the visible
  // channel set changes, otherwise highlight + now-title update
  StringBuilder sigB=new StringBuilder();
  sigB.append(tgLoaded?1:0).append('|').append(tgCat).append('|').append(tgDay).append('|');
  for(String[] c:tgChans)sigB.append(c[0]).append(',');
  String sig=sigB.toString();
  if(!sig.equals(tgChanRowSig)){
   tgChanRowSig=sig;tgChanRows.clear();tgChanNowViews.clear();
   tgChanList.removeAllViews();
   if(tgChans.isEmpty()){
    TextView x=tv(tgLoaded
     ?(tgCat>0?"🕳 Τίποτα σε "+tgCats[tgCat]+"\nγια "+tgDayLabel(tgDay)+"."
       :"🕳 Κανένα κανάλι εδώ.")
     :"⏳ Φόρτωση καναλιών…",16,false,panelMuted());
    x.setPadding(dp(10),dp(16),dp(10),dp(16));tgChanList.addView(x);}
   for(int i=0;i<tgChans.size();i++){
    final int ci=i;String[] ch=tgChans.get(i);
    LinearLayout r=row();r.setGravity(Gravity.CENTER_VERTICAL);
    r.setPadding(dp(10),dp(7),dp(8),dp(7));
    View dot=new View(this);GradientDrawable dd=new GradientDrawable();
    dd.setShape(GradientDrawable.OVAL);dd.setColor(tgProvColor(ch[2]));
    LinearLayout.LayoutParams dp2=new LinearLayout.LayoutParams(dp(9),dp(9));
    dp2.setMargins(0,0,dp(9),0);r.addView(dot,dp2);dot.setBackground(dd);
    LinearLayout col=new LinearLayout(this);
    col.setOrientation(LinearLayout.VERTICAL);
    TextView nm=tv(ch[1],17,true,panelFg());nm.setSingleLine(true);
    nm.setEllipsize(TextUtils.TruncateAt.END);col.addView(nm);
    TextView nw=tv("",12,false,panelMuted());nw.setSingleLine(true);
    nw.setEllipsize(TextUtils.TruncateAt.END);col.addView(nw);
    tgChanNowViews.add(nw);
    r.addView(col,new LinearLayout.LayoutParams(0,-2,1));
    r.setOnClickListener(v->{tgChanIdx=ci;tgSel=0;tgZone=2;
     tgLastZone=2;tgSaveChan();tgRender();});
    LinearLayout.LayoutParams rp=new LinearLayout.LayoutParams(-1,-2);
    rp.setMargins(0,dp(2),0,dp(2));tgChanList.addView(r,rp);
    tgChanRows.add(r);}}
  for(int i=0;i<tgChanRows.size()&&i<tgChans.size();i++){
   String nt=nowTitles.get(tgChans.get(i)[0]);
   tgChanNowViews.get(i).setText(nt==null?"":"🔴 "+nt);
   tgPaintChanRow(i);}
  String chanId=tgChans.isEmpty()?"":tgChans.get(tgChanIdx)[0];
  String chanName=tgChans.isEmpty()?"":tgChans.get(tgChanIdx)[1];
  tgProgHead.setText(chanName+"  ·  "+tgDayLabel(tgDay)
   +(tgCat>0?"  ·  "+tgCats[tgCat]:""));
  Calendar dc=Calendar.getInstance(TimeZone.getTimeZone("Europe/Athens"));
  dc.set(Calendar.HOUR_OF_DAY,0);dc.set(Calendar.MINUTE,0);
  dc.set(Calendar.SECOND,0);dc.set(Calendar.MILLISECOND,0);
  dc.add(Calendar.DAY_OF_YEAR,tgDay);
  long dayStart=dc.getTimeInMillis();
  dc.add(Calendar.DAY_OF_YEAR,1);
  long dayEnd=dc.getTimeInMillis();
  tgShown=new ArrayList<>();
  List<String[]> chanProgs=tgByChan.get(chanId);
  if(tgLoaded&&chanProgs!=null)for(String[] it:chanProgs){
   long st=Long.parseLong(it[1]),en=Long.parseLong(it[2]);
   boolean inDay=st>=dayStart&&st<dayEnd;
   boolean nowPlaying=tgDay==0&&st<=now&&now<en;
   if(!inDay&&!nowPlaying)continue;
   if(tgDay==0&&en<=now)continue;
   if(tgCat>0&&!it[5].equals(tgCats[tgCat]))continue;
   tgShown.add(it);}
  if(tgCat>0)tgProgHead.setText(tgCats[tgCat]
   +"  ·  "+tgDayLabel(tgDay)+"  ·  "+chanName
   +"  ·  "+tgShown.size()+" εκπομπές");
  if(tgSel>=tgShown.size())tgSel=Math.max(0,tgShown.size()-1);
  // programme rows cached per channel/day/category/minute
  String psig=chanId+"|"+tgDay+"|"+tgCat+"|"+tgLoaded+"|"
   +(now/60000)+"|"+tgReminders().size()+"|"+tgError+"|"
   +System.identityHashCode(tgData)+"|"+tgShown.size();
  if(!psig.equals(tgProgRowSig)){
   tgProgRowSig=psig;tgProgRows.clear();tgProgTitleViews.clear();
   tgProgList.removeAllViews();
   if(!tgLoaded){
    TextView x=tv("⏳ Φόρτωση προγράμματος…",19,false,panelMuted());
    x.setPadding(dp(10),dp(18),dp(10),dp(18));tgProgList.addView(x);
   }else if(tgShown.isEmpty()){
    TextView x=tv(tgError.isEmpty()
     ?"🕳 Τίποτα εδώ για αυτή την επιλογή.":"⚠ "+tgError,
     18,false,panelMuted());
    x.setPadding(dp(10),dp(18),dp(10),dp(18));tgProgList.addView(x);}
   for(int i=0;i<tgShown.size();i++){
    final int pi=i;String[] it=tgShown.get(i);
    long st=Long.parseLong(it[1]),en=Long.parseLong(it[2]);
    boolean live=st<=now&&now<en;
    LinearLayout r=row();r.setGravity(Gravity.CENTER_VERTICAL);
    r.setPadding(dp(12),dp(8),dp(10),dp(8));
    LinearLayout tcol=new LinearLayout(this);
    tcol.setOrientation(LinearLayout.VERTICAL);
    TextView tm=tv(tgTime(st),18,true,
     live?Color.rgb(255,193,7):panelFg());
    tm.setGravity(Gravity.CENTER);tcol.addView(tm);
    TextView te=tv("–"+tgTime(en),12,false,panelMuted());
    te.setGravity(Gravity.CENTER);tcol.addView(te);
    r.addView(tcol,new LinearLayout.LayoutParams(dp(74),-2));
    TextView ic=tv(it[5],11,false,panelMuted());
    ic.setGravity(Gravity.CENTER);ic.setSingleLine(true);
    r.addView(ic,new LinearLayout.LayoutParams(dp(86),-2));
    LinearLayout col=new LinearLayout(this);
    col.setOrientation(LinearLayout.VERTICAL);
    TextView ti=tv((live?"🔴 ":"")+it[3],19,live,panelFg());
    ti.setSingleLine(true);ti.setTag("mmTitle");makeMarquee(ti);
    col.addView(ti);tgProgTitleViews.add(ti);
    if(live&&en>st){
     LinearLayout bar=new LinearLayout(this);
     bar.setBackgroundColor(Color.argb(70,255,255,255));
     View fill=new View(this);
     fill.setBackgroundColor(Color.rgb(255,193,7));
     float frac=Math.min(1f,Math.max(0f,(now-st)/(float)(en-st)));
     bar.addView(fill,new LinearLayout.LayoutParams(0,dp(4),frac));
     View rest=new View(this);
     bar.addView(rest,new LinearLayout.LayoutParams(0,dp(4),1f-frac));
     LinearLayout.LayoutParams bp=new LinearLayout.LayoutParams(-1,dp(4));
     bp.setMargins(0,dp(5),dp(8),dp(2));col.addView(bar,bp);}
    r.addView(col,new LinearLayout.LayoutParams(0,-2,1));
    if(tgHasReminder(it)){
     TextView bell=tv("🔔",18,false,Color.rgb(255,193,7));
     r.addView(bell);}
    r.setOnClickListener(v->{tgSel=pi;tgZone=2;tgLastZone=2;
     tgRender();tgDetails(it);});
    LinearLayout.LayoutParams rp=new LinearLayout.LayoutParams(-1,-2);
    rp.setMargins(0,dp(2),0,dp(2));tgProgList.addView(r,rp);
    tgProgRows.add(r);}}
  for(int i=0;i<tgProgRows.size();i++)tgPaintProgRow(i);
  tgChanSv.post(()->{
   if(tgChanIdx<tgChanRows.size()){
    View v=tgChanRows.get(tgChanIdx);
    tgChanSv.smoothScrollTo(0,Math.max(0,v.getTop()-dp(60)));}});
  tgProgSv.post(()->{
   if(tgSel<tgProgRows.size()){
    View v=tgProgRows.get(tgSel);
    tgProgSv.smoothScrollTo(0,Math.max(0,v.getTop()-dp(50)));}});}
 void tgFilterClick(int fi){
  int kind=(fi>=0&&fi<tgChipKinds.length)?tgChipKinds[fi]:(fi<7?0:7);
  if(kind==0){
   tgCat=fi;tgSel=0;tgChanIdx=0;tgChans=new ArrayList<>();tgRender();
  }else if(kind==1){
   int ndays=Math.min(10,tgMaxDay+1);
   String[] days=new String[ndays];
   for(int i=0;i<ndays;i++)
    days[i]=(i==tgDay?"✓ ":"")+"📅 "+tgDayLabel(i);
   showList("📅 Ημέρα",days,w->{tgDay=w;tgSel=0;tgChanIdx=0;tgChans=new ArrayList<>();tgRender();});
  }else if(kind>=2&&kind<=5){
   // Όλα / Ελεύθερα / Magenta / Nova - only visible groups
   tgProv=kind-2;tgChanIdx=0;tgSel=0;tgChans=new ArrayList<>();
   tgRender();tgSaveChan();
  }else if(kind==6){
   tgGroupsDialog(tgProviderIdx());
  }else{
   List<String[]> rems=tgReminders();
   if(rems.isEmpty()){
    Toast.makeText(this,"🔔 Καμία υπενθύμιση — OK σε εκπομπή για να βάλετε",
     Toast.LENGTH_LONG).show();return;}
   String[] names=new String[rems.size()];
   SimpleDateFormat df=new SimpleDateFormat("EEE dd/MM HH:mm",
    new Locale("el","GR"));
   df.setTimeZone(TimeZone.getTimeZone("Europe/Athens"));
   for(int i=0;i<rems.size();i++)
    names[i]="🔔 "+df.format(new Date(Long.parseLong(rems.get(i)[0])))
     +" · "+rems.get(i)[1]+" · "+rems.get(i)[2];
   showList("🔔 Υπενθυμίσεις — OK αφαιρεί",names,w->{
    String[] f=rems.get(w);
    tgRemoveReminder(Long.parseLong(f[0]),f[1],f[2]);
    Toast.makeText(this,"Η υπενθύμιση αφαιρέθηκε",
     Toast.LENGTH_SHORT).show();
    tgRender();});}}

 String tgDescFormat(String desc){
  // EPG descriptions arrive as one wall of text; break them
  // into spaced readable lines (sentences / ; parts), no
  // words changed or invented.
  if(desc==null||desc.trim().isEmpty())return "Χωρίς περιγραφή.";
  String d=desc.replace("\n"," ").replaceAll("\\s+"," ").trim();
  StringBuilder out=new StringBuilder();
  for(String part:d.split(";")){
   String q=part.trim();
   if(q.isEmpty())continue;
   // split long part into sentences, keep short ones together
   String[] sents=q.split("(?<=\\.)\\s+(?=[Α-ΩA-Z0-9«])");
   StringBuilder line=new StringBuilder();
   for(String sn:sents){
    if(line.length()>0&&line.length()+sn.length()>150){
     out.append("•  ").append(line.toString().trim()).append("\n\n");
     line=new StringBuilder();}
    if(line.length()>0)line.append(" ");
    line.append(sn.trim());}
   if(line.length()>0)
    out.append("•  ").append(line.toString().trim()).append("\n\n");}
  String r=out.toString().trim();
  return r.isEmpty()?d:r;}
 LinearLayout tgInfoRow(String icon,String label,String value){
  LinearLayout r=row();r.setGravity(Gravity.CENTER_VERTICAL);
  r.setPadding(dp(14),dp(10),dp(14),dp(10));
  GradientDrawable g=grad(new int[]{Color.argb(105,36,70,128),
   Color.argb(90,18,42,84)},18);
  g.setStroke(1,Color.argb(70,255,255,255));r.setBackground(g);
  TextView ic=tv(icon,21,false,panelFg());ic.setGravity(Gravity.CENTER);
  r.addView(ic,new LinearLayout.LayoutParams(dp(42),-2));
  LinearLayout col=new LinearLayout(this);
  col.setOrientation(LinearLayout.VERTICAL);
  TextView lb=tv(label,12,true,panelMuted());lb.setLetterSpacing(0.12f);
  col.addView(lb);
  TextView vl=tv(value,19,true,panelFg());vl.setSingleLine(true);
  vl.setEllipsize(TextUtils.TruncateAt.END);col.addView(vl);
  r.addView(col,new LinearLayout.LayoutParams(0,-2,1));
  LinearLayout.LayoutParams rp=new LinearLayout.LayoutParams(-1,-2);
  rp.setMargins(0,dp(4),0,dp(4));r.setLayoutParams(rp);
  return r;}
 void tgDetails(String[] it){
  long st=Long.parseLong(it[1]),en=Long.parseLong(it[2]);
  long now=System.currentTimeMillis();boolean live=st<=now&&now<en;
  Dialog d=glassDialog();
  Calendar dc=Calendar.getInstance(TimeZone.getTimeZone("Europe/Athens"));
  dc.setTimeInMillis(st);
  String[] dn={"Κυριακή","Δευτέρα","Τρίτη","Τετάρτη","Πέμπτη","Παρασκευή","Σάββατο"};
  LinearLayout root=panelRootCompact();
  LinearLayout head=row();head.setGravity(Gravity.CENTER_VERTICAL);
  View accent=new View(this);
  accent.setBackground(grad(new int[]{lighten(accent(),38),
   darken(accent(),28)},8));
  LinearLayout.LayoutParams ap=new LinearLayout.LayoutParams(dp(6),dp(46));
  ap.setMargins(0,0,dp(16),0);head.addView(accent,ap);
  TextView t=tv((live?"🔴 ":"")+it[3],30,true,panelFg());
  t.setSingleLine(true);t.setEllipsize(TextUtils.TruncateAt.END);
  t.setTypeface(Typeface.create("sans-serif-medium",Typeface.NORMAL));
  head.addView(t,new LinearLayout.LayoutParams(0,-2,1));
  if(live){
   TextView lv=tv("  🔴 ΤΩΡΑ  ",16,true,Color.WHITE);
   lv.setGravity(Gravity.CENTER);lv.setPadding(dp(12),dp(6),dp(12),dp(6));
   GradientDrawable lg=new GradientDrawable();
   lg.setCornerRadius(dp(20));lg.setColor(Color.argb(215,185,28,28));
   lv.setBackground(lg);head.addView(lv);}
  root.addView(head);
  View rule=new View(this);
  rule.setBackgroundColor(dark?Color.argb(58,255,255,255)
   :Color.argb(60,20,60,110));
  LinearLayout.LayoutParams rp2=new LinearLayout.LayoutParams(-1,1);
  rp2.setMargins(0,dp(14),0,dp(10));root.addView(rule,rp2);
  LinearLayout body=row();body.setGravity(Gravity.TOP);
  // left: info cards with icons, one fact per card
  LinearLayout left=new LinearLayout(this);
  left.setOrientation(LinearLayout.VERTICAL);
  left.addView(tgInfoRow("📺","ΚΑΝΑΛΙ",tgChanName(it[0])));
  left.addView(tgInfoRow("📅","ΗΜΕΡΑ",
   dn[dc.get(Calendar.DAY_OF_WEEK)-1]+" "
   +dc.get(Calendar.DAY_OF_MONTH)+"/"+(dc.get(Calendar.MONTH)+1)));
  left.addView(tgInfoRow("🕐","ΩΡΑ",
   tgTime(st)+" – "+tgTime(en)));
  left.addView(tgInfoRow("⏱","ΔΙΑΡΚΕΙΑ",
   Math.max(1,(en-st)/60000)+" λεπτά"));
  left.addView(tgInfoRow("—","ΚΑΤΗΓΟΡΙΑ",it[5]));
  if(!it[6].isEmpty())
   left.addView(tgInfoRow("🔞","ΚΑΤΑΛΛΗΛΟΤΗΤΑ",it[6]));
  if(tgHasReminder(it))
   left.addView(tgInfoRow("🔔","ΥΠΕΝΘΥΜΙΣΗ","2′ πριν ✓"));
  if(live&&en>st){
   LinearLayout bar=new LinearLayout(this);
   bar.setBackgroundColor(Color.argb(70,255,255,255));
   View fill=new View(this);fill.setBackgroundColor(Color.rgb(255,193,7));
   float frac=Math.min(1f,Math.max(0f,(now-st)/(float)(en-st)));
   bar.addView(fill,new LinearLayout.LayoutParams(0,dp(6),frac));
   View rest=new View(this);
   bar.addView(rest,new LinearLayout.LayoutParams(0,dp(6),1f-frac));
   LinearLayout.LayoutParams bp=new LinearLayout.LayoutParams(-1,dp(6));
   bp.setMargins(dp(4),dp(12),dp(4),dp(2));left.addView(bar,bp);
   TextView rem=tv("⏳ Απομένουν "
    +Math.max(1,(en-now)/60000)+" λεπτά",15,false,panelMuted());
   rem.setGravity(Gravity.CENTER);left.addView(rem);}
  body.addView(left,new LinearLayout.LayoutParams(dp(320),-2));
  View vrule=new View(this);
  vrule.setBackgroundColor(dark?Color.argb(46,255,255,255)
   :Color.argb(46,20,60,110));
  LinearLayout.LayoutParams vr=new LinearLayout.LayoutParams(1,-1);
  vr.setMargins(dp(18),0,dp(18),0);body.addView(vrule,vr);
  // right: description, spaced lines, ▲▼ scrolls
  LinearLayout right=new LinearLayout(this);
  right.setOrientation(LinearLayout.VERTICAL);
  TextView rh=tv("📝  ΠΕΡΙΓΡΑΦΗ",13,true,panelMuted());
  rh.setLetterSpacing(0.16f);rh.setPadding(dp(6),0,0,dp(6));
  right.addView(rh);
  final ScrollView sv=new ScrollView(this);sv.setFillViewport(true);
  sv.setVerticalScrollBarEnabled(false);
  TextView desc=tv(tgDescFormat(it[4]),20,false,panelFg());
  desc.setLineSpacing(7f,1.32f);desc.setPadding(dp(8),dp(4),dp(14),dp(10));
  sv.addView(desc);
  right.addView(sv,new LinearLayout.LayoutParams(-1,0,1));
  body.addView(right,new LinearLayout.LayoutParams(0,-1,1));
  root.addView(body,new LinearLayout.LayoutParams(-1,0,1));
  boolean has=tgHasReminder(it);
  Button bell=panelButton(st<=now?"🔴 Έχει ξεκινήσει"
   :has?"✕ Αφαίρεση 🔔":"🔔 Υπενθύμιση 2′ πριν",v->{
    if(st>now){tgToggleReminder(it);d.dismiss();tgRender();}});
  LinearLayout foot=panelFooter(d,bell);root.addView(foot);
  d.setOnKeyListener((dlg,code,ev)->{
   if(ev.getAction()==KeyEvent.ACTION_DOWN)pokeSaver();
   if(ev.getAction()!=KeyEvent.ACTION_DOWN)return false;
   if(code==KeyEvent.KEYCODE_DPAD_DOWN){
    sv.smoothScrollBy(0,dp(90));return true;}
   if(code==KeyEvent.KEYCODE_DPAD_UP){
    sv.smoothScrollBy(0,-dp(90));return true;}
   if(code==KeyEvent.KEYCODE_PAGE_DOWN||code==KeyEvent.KEYCODE_CHANNEL_DOWN){
    sv.smoothScrollBy(0,dp(320));return true;}
   if(code==KeyEvent.KEYCODE_PAGE_UP||code==KeyEvent.KEYCODE_CHANNEL_UP){
    sv.smoothScrollBy(0,-dp(320));return true;}
   return false;});
  showPanelBig(d,root);
  bell.postDelayed(()->bell.requestFocus(),140);}
 void tgToggleReminder(String[] it){
  long st=Long.parseLong(it[1]);
  if(st<=System.currentTimeMillis()){
   Toast.makeText(this,"🔴 Έχει ήδη ξεκινήσει",Toast.LENGTH_SHORT).show();return;}
  String chan=tgChanName(it[0]);
  if(tgHasReminder(it)){
   tgRemoveReminder(st,chan,it[3]);
   Toast.makeText(this,"Η υπενθύμιση αφαιρέθηκε",Toast.LENGTH_SHORT).show();
   return;}
  String cur=sp.getString("tvreminders","");
  sp.edit().putString("tvreminders",cur+st+"\t"+chan+"\t"
   +it[3].replace("\t"," ")+"\n").apply();
  scheduleTvReminder(this,st,chan,it[3]);
  Toast.makeText(this,"🔔 "+it[3]+" — ειδοποίηση 2′ πριν",
   Toast.LENGTH_LONG).show();
  if(!canOverlay(this)){
   Toast.makeText(this,
    "Για πλαίσιο στη μέση της οθόνης: άδεια «Εμφάνιση πάνω από άλλες εφαρμογές»",
    Toast.LENGTH_LONG).show();
   try{startActivity(new Intent(
    android.provider.Settings.ACTION_MANAGE_OVERLAY_PERMISSION,
    Uri.parse("package:"+getPackageName())));}catch(Exception e){}}}
 void tgRemoveReminder(long st,String chan,String title){
  StringBuilder keep=new StringBuilder();
  for(String ln:sp.getString("tvreminders","").split("\n")){
   if(ln.trim().isEmpty())continue;
   String[] f=ln.split("\t",-1);
   if(f.length>=3&&f[0].equals(String.valueOf(st))
    &&f[1].equals(chan)&&f[2].equals(title))continue;
   keep.append(ln).append("\n");}
  sp.edit().putString("tvreminders",keep.toString()).apply();
  cancelTvReminder(this,st,chan,title);}
 static PendingIntent tvReminderIntent(Context ctx,long start,
  String channel,String title){
  Intent i=new Intent(ctx,ReminderReceiver.class);
  i.setAction("gr.ellinikos.launcher.TVREMIND."+start+"."
   +(channel+title).hashCode());
  i.putExtra("start",start);i.putExtra("mins",2);
  i.putExtra("title",title);i.putExtra("channel",channel);
  i.putExtra("center",true);
  int flags=PendingIntent.FLAG_UPDATE_CURRENT;
  if(Build.VERSION.SDK_INT>=23)flags|=PendingIntent.FLAG_IMMUTABLE;
  return PendingIntent.getBroadcast(ctx,
   (int)(start/60000)+(channel+title).hashCode(),i,flags);}
 static void scheduleTvReminder(Context ctx,long start,
  String channel,String title){
  long when=start-2*60000L;
  if(when<=System.currentTimeMillis())when=System.currentTimeMillis()+5000;
  AlarmManager am=(AlarmManager)ctx.getSystemService(Context.ALARM_SERVICE);
  if(am==null)return;
  PendingIntent pi=tvReminderIntent(ctx,start,channel,title);
  try{
   if(Build.VERSION.SDK_INT>=23)
    am.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP,when,pi);
   else am.setExact(AlarmManager.RTC_WAKEUP,when,pi);
  }catch(Exception e){
   try{am.set(AlarmManager.RTC_WAKEUP,when,pi);}catch(Exception e2){}}}
 static void cancelTvReminder(Context ctx,long start,
  String channel,String title){
  AlarmManager am=(AlarmManager)ctx.getSystemService(Context.ALARM_SERVICE);
  if(am!=null)am.cancel(tvReminderIntent(ctx,start,channel,title));}

 // ================= Simkl / Reminders =================
 // ---- Simkl (optional): PIN/device connect, token on device only.
 // Needs a free Simkl developer app client_id (simkl.com/settings/
 // developer) because Simkl does not issue tokens without one.
 void showSimkl(){
  String token=sp.getString("simkl_token","");
  if(!token.isEmpty()){
   String last=sp.getString("simkl_last","—");
   showList("🎬 Simkl — Συνδεδεμένο ✓",new String[]{
    "Κατάσταση: συνδεδεμένο","Τελευταίος συγχρονισμός: "+last,
    "Άνοιγμα simkl.com","Αποσύνδεση Simkl"},w->{
    if(w==2)showWeb("https://simkl.com/","Simkl");
    else if(w==3){sp.edit().remove("simkl_token").remove("simkl_refresh").remove("simkl_exp").apply();
     Toast.makeText(this,"Το Simkl αποσυνδέθηκε",Toast.LENGTH_SHORT).show();}
    else showText("Simkl","Συνδεδεμένο ✓\nΗ σύνδεση Simkl είναι ενεργή.\nΤελευταίος συγχρονισμός: "+last);});
   return;}
  String cid=sp.getString("simkl_client","");
  if(cid.isEmpty()){showSimklClientPhone();return;}
  showList("🎬 Simkl",new String[]{
   "Σύνδεση με QR / PIN",
   "Αλλαγή client_id από κινητό (QR)",
   "Διαγραφή client_id"},w->{
   if(w==0)simklPinFlow();
   else if(w==1)showSimklClientPhone();
   else{sp.edit().remove("simkl_client").apply();
    Toast.makeText(this,"Το client_id διαγράφηκε",Toast.LENGTH_SHORT).show();}});
 }
 // v5.5: enter the Simkl client_id FROM THE PHONE, no typing on
 // the TV. A one-time local web form runs on the TV (same Wi-Fi),
 // the TV shows its QR; scan it, paste the client_id copied from
 // simkl.com/settings/developer, tap Αποστολή. Random token in the
 // link, single use, 5-minute expiry, server stops on close.
 ServerSocket simklSrv=null;
 String lanIp(){
  try{Enumeration<NetworkInterface> ifs=NetworkInterface.getNetworkInterfaces();
   String best=null;
   while(ifs.hasMoreElements()){NetworkInterface ni=ifs.nextElement();
    if(!ni.isUp()||ni.isLoopback())continue;
    Enumeration<InetAddress> ads=ni.getInetAddresses();
    while(ads.hasMoreElements()){InetAddress a=ads.nextElement();
     if(a instanceof Inet4Address&&a.isSiteLocalAddress()){
      String ip=a.getHostAddress();
      if(ip.startsWith("192.168."))return ip;
      if(best==null)best=ip;}}}
   return best;}catch(Exception e){return null;}}
 void showSimklClientPhone(){
  Dialog d=glassDialog();LinearLayout root=panelRoot("🎬 Simkl — client_id από κινητό",
   "ΧΩΡΙΣ ΠΛΗΚΤΡΟΛΟΓΗΣΗ ΣΤΗΝ TV · ΙΔΙΟ WI-FI");
  final TextView status=tv("Ετοιμάζω σύνδεσμο για το κινητό…",19,true,panelFg());
  status.setLineSpacing(4f,1.2f);status.setPadding(10,14,10,6);
  final LinearLayout body=row();body.setGravity(Gravity.CENTER_VERTICAL);
  root.addView(body,new LinearLayout.LayoutParams(-1,0,1));
  root.addView(status);
  Button manual=panelButton("Πληκτρολόγηση στην TV",v->{d.dismiss();showSimklClientManual();});
  root.addView(panelFooter(d,manual));
  final boolean[] done={false};
  d.setOnDismissListener(dg->{done[0]=true;
   try{if(simklSrv!=null)simklSrv.close();}catch(Exception e){}simklSrv=null;});
  showPanel(d,root);
  final String ip=lanIp();
  if(ip==null){status.setText("Δεν βρέθηκε τοπικό δίκτυο (Wi-Fi). Συνδέστε την TV στο ίδιο Wi-Fi με το κινητό και ξαναδοκιμάστε, ή πατήστε «Πληκτρολόγηση στην TV».");return;}
  final String token=UUID.randomUUID().toString().replace("-","").substring(0,16);
  new Thread(()->{
   try{
    final ServerSocket srv=new ServerSocket(0);
    simklSrv=srv;srv.setSoTimeout(1000);
    final int port=srv.getLocalPort();
    final String url="http://"+ip+":"+port+"/?t="+token;
    runOnUiThread(()->{
     if(done[0])return;
     ImageView qr=new ImageView(this);
     Bitmap bmp=qrBitmap(url,720);
     if(bmp!=null)qr.setImageBitmap(bmp);
     qr.setContentDescription("QR εισαγωγής client_id Simkl από κινητό");
     GradientDrawable card=new GradientDrawable();card.setColor(Color.WHITE);
     card.setCornerRadius(28);qr.setBackground(card);qr.setPadding(18,18,18,18);
     body.addView(qr,new LinearLayout.LayoutParams(dp(290),dp(290)));
     TextView info=tv("1) Στο κινητό αντιγράψτε το client_id από simkl.com/settings/developer (Copy).\n"
      +"2) Σκανάρετε αυτό το QR με την κάμερα του κινητού.\n"
      +"3) Επικολλήστε το client_id στη φόρμα και πατήστε «Αποστολή στην TV».\n\n"
      +"Μετά θα εμφανιστεί εδώ το QR σύνδεσης Simkl (PIN) για το «Allow».\n"
      +"Ο σύνδεσμος ισχύει μία φορά, για 5 λεπτά, μόνο στο τοπικό σας Wi-Fi.\n\n"+url,
      18,false,panelFg());
     info.setLineSpacing(4f,1.18f);info.setPadding(28,10,10,10);
     body.addView(info,new LinearLayout.LayoutParams(0,-2,1));
     status.setText("⏳ Περιμένω το client_id από το κινητό…");});
    long deadline=System.currentTimeMillis()+5*60*1000L;
    while(!done[0]&&System.currentTimeMillis()<deadline){
     Socket sock=null;
     try{sock=srv.accept();}catch(Exception e){continue;}
     try{
      sock.setSoTimeout(5000);
      InputStream in=sock.getInputStream();
      ByteArrayOutputStream hb=new ByteArrayOutputStream();
      int b;String head="";
      while((b=in.read())!=-1){hb.write(b);
       if(hb.size()>16384)break;
       head=hb.toString("UTF-8");
       if(head.endsWith("\r\n\r\n"))break;}
      String first=head.split("\r\n")[0];
      int clen=0;
      for(String ln:head.split("\r\n"))
       if(ln.toLowerCase(Locale.US).startsWith("content-length:"))
        try{clen=Integer.parseInt(ln.substring(15).trim());}catch(Exception e){}
      String reqBody="";
      if(clen>0&&clen<8192){byte[] buf=new byte[clen];int got=0;
       while(got<clen){int r=in.read(buf,got,clen-got);if(r<0)break;got+=r;}
       reqBody=new String(buf,0,got,"UTF-8");}
      boolean tokOk=first.contains("t="+token);
      String html;int code=200;
      if(!tokOk){code=403;html=simklFormPage("Ο σύνδεσμος έληξε ή δεν είναι έγκυρος. Ξανανοίξτε το Simkl στην TV για νέο QR.",token,false);}
      else if(first.startsWith("POST")){
       String cidVal="";
       for(String pair:reqBody.split("&")){
        String[] kv=pair.split("=",2);
        if(kv.length==2&&kv[0].equals("cid"))
         cidVal=URLDecoder.decode(kv[1],"UTF-8").trim();}
       if(cidVal.length()>=16&&cidVal.matches("[A-Za-z0-9_\\-]+")){
        sp.edit().putString("simkl_client",cidVal).apply();
        html=simklFormPage("✅ Το client_id στάλθηκε στην TV. Κοιτάξτε την τηλεόραση για το QR σύνδεσης Simkl.",token,true);
        writeHttp(sock,200,html);
        done[0]=true;
        runOnUiThread(()->{try{d.dismiss();}catch(Exception e){}
         Toast.makeText(this,"🎬 client_id ελήφθη από το κινητό ✓",Toast.LENGTH_LONG).show();
         simklPinFlow();});
        break;
       }else html=simklFormPage("Το client_id δεν φαίνεται σωστό. Αντιγράψτε το ξανά από simkl.com/settings/developer και επικολλήστε το.",token,false);
      }else html=simklFormPage("",token,false);
      writeHttp(sock,code,html);
     }catch(Exception e){}finally{try{sock.close();}catch(Exception e){}}
    }
    try{srv.close();}catch(Exception e){}
    if(!done[0])runOnUiThread(()->{
     if(!done[0])status.setText("⌛ Ο σύνδεσμος έληξε (5 λεπτά). Κλείστε και ξανανοίξτε το Simkl για νέο QR.");});
   }catch(Exception e){
    runOnUiThread(()->status.setText("Δεν ξεκίνησε η τοπική φόρμα. Δοκιμάστε «Πληκτρολόγηση στην TV»."));}
  }).start();
 }
 void writeHttp(Socket sock,int code,String html)throws Exception{
  byte[] bytes=html.getBytes("UTF-8");
  OutputStream os=sock.getOutputStream();
  String h="HTTP/1.1 "+code+" OK\r\nContent-Type: text/html; charset=utf-8\r\n"
   +"Content-Length: "+bytes.length+"\r\nConnection: close\r\nCache-Control: no-store\r\n\r\n";
  os.write(h.getBytes("UTF-8"));os.write(bytes);os.flush();}
 String simklFormPage(String msg,String token,boolean donePage){
  return "<!doctype html><html lang=\"el\"><head><meta charset=\"utf-8\">"
   +"<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
   +"<title>Simkl client_id → TV</title><style>"
   +"body{font-family:system-ui,sans-serif;background:#0b1220;color:#e8eef7;margin:0;padding:24px}"
   +"h1{font-size:24px} p{line-height:1.5;color:#b9c7dd}"
   +"input{width:100%;box-sizing:border-box;font-size:18px;padding:16px;border-radius:14px;"
   +"border:1px solid #33415e;background:#16233f;color:#fff;margin:14px 0}"
   +"button{width:100%;font-size:20px;font-weight:700;padding:16px;border:0;border-radius:14px;"
   +"background:#2563eb;color:#fff} .msg{background:#16233f;border-radius:14px;padding:16px}"
   +"</style></head><body><h1>🎬 Simkl client_id</h1>"
   +(msg.isEmpty()?"":"<p class=\"msg\">"+msg+"</p>")
   +(donePage?"":"<p>Επικολλήστε το client_id που αντιγράψατε από "
     +"simkl.com/settings/developer και πατήστε αποστολή. Θα πάει μόνο στην TV σας, στο τοπικό Wi-Fi.</p>"
     +"<form method=\"POST\" action=\"/save?t="+token+"\">"
     +"<input name=\"cid\" autocomplete=\"off\" autocapitalize=\"none\" spellcheck=\"false\" "
     +"placeholder=\"Επικόλληση client_id εδώ\" required>"
     +"<button type=\"submit\">Αποστολή στην TV</button></form>")
   +"</body></html>";}
 void showSimklClientManual(){
  Dialog d=glassDialog();LinearLayout root=panelRoot("🎬 Σύνδεση Simkl (προαιρετικό)",
   "Χρειάζεται δωρεάν client_id εφαρμογής Simkl");
  TextView info=tv("Το Simkl δίνει σύνδεση μόνο σε εγγεγραμμένη εφαρμογή.\n"
   +"Από κινητό/υπολογιστή: simkl.com/settings/developer → εφαρμογή (TV / devices) → αντιγράψτε το client_id.\n"
   +"Προτιμήστε την εισαγωγή από κινητό με QR (χωρίς πληκτρολόγηση εδώ)· εδώ είναι η χειροκίνητη εναλλακτική.\n"
   +"Η σύνδεση Simkl είναι προαιρετική.",18,false,panelFg());
  info.setLineSpacing(4f,1.2f);info.setPadding(10,18,10,10);root.addView(info);
  EditText e=new EditText(this);e.setHint("client_id Simkl…");e.setTextSize(20);
  e.setTextColor(panelFg());e.setHintTextColor(panelMuted());e.setPadding(28,20,28,20);
  GradientDrawable eg=grad(new int[]{Color.argb(150,16,30,58),Color.argb(140,10,22,46)},24);
  eg.setStroke(1,Color.argb(90,190,220,255));e.setBackground(eg);
  LinearLayout.LayoutParams ep=new LinearLayout.LayoutParams(-1,-2);ep.setMargins(0,16,0,0);
  root.addView(e,ep);
  Button save=panelButton("Σύνδεση με QR / PIN",v->{
   String v2=e.getText().toString().trim();
   if(v2.length()<8){Toast.makeText(this,"Βάλτε πρώτα το client_id",Toast.LENGTH_LONG).show();return;}
   sp.edit().putString("simkl_client",v2).apply();d.dismiss();simklPinFlow();});
  View spc=new View(this);root.addView(spc,new LinearLayout.LayoutParams(-1,0,1));
  root.addView(panelFooter(d,save));showPanel(d,root);
  e.postDelayed(()->e.requestFocus(),120);}
 String enc(String x){try{return URLEncoder.encode(x,"UTF-8");}catch(Exception e){return x;}}
 String httpForm(String url,String form,String bearer){
  try{HttpURLConnection c=(HttpURLConnection)new URL(url).openConnection();
   c.setRequestMethod(form==null?"GET":"POST");c.setConnectTimeout(9000);c.setReadTimeout(9000);
   c.setRequestProperty("User-Agent","GreekTVLauncher/5.6");
   c.setRequestProperty("simkl-api-key",sp.getString("simkl_client",""));
   if(bearer!=null&&!bearer.isEmpty())c.setRequestProperty("Authorization","Bearer "+bearer);
   if(form!=null){c.setDoOutput(true);
    c.setRequestProperty("Content-Type","application/x-www-form-urlencoded");
    OutputStream os=c.getOutputStream();os.write(form.getBytes("UTF-8"));os.close();}
   InputStream in=c.getResponseCode()<400?c.getInputStream():c.getErrorStream();
   if(in==null)return "";
   BufferedReader br=new BufferedReader(new InputStreamReader(in,"UTF-8"));
   StringBuilder sb=new StringBuilder();String l;
   while((l=br.readLine())!=null&&sb.length()<500000)sb.append(l);
   return sb.toString();}catch(Exception e){return "";}}
 String httpJson(String url,String json,String bearer){
  try{HttpURLConnection c=(HttpURLConnection)new URL(url).openConnection();
   c.setRequestMethod("POST");c.setConnectTimeout(9000);c.setReadTimeout(9000);
   c.setRequestProperty("User-Agent","GreekTVLauncher/5.6");
   c.setRequestProperty("simkl-api-key",sp.getString("simkl_client",""));
   c.setRequestProperty("Content-Type","application/json");
   if(bearer!=null&&!bearer.isEmpty())c.setRequestProperty("Authorization","Bearer "+bearer);
   c.setDoOutput(true);OutputStream os=c.getOutputStream();
   os.write(json.getBytes("UTF-8"));os.close();
   InputStream in=c.getResponseCode()<400?c.getInputStream():c.getErrorStream();
   if(in==null)return "";
   BufferedReader br=new BufferedReader(new InputStreamReader(in,"UTF-8"));
   StringBuilder sb=new StringBuilder();String l;
   while((l=br.readLine())!=null&&sb.length()<500000)sb.append(l);
   return sb.toString();}catch(Exception e){return "";}}
 // ---- QR code (byte mode, EC level M, versions 1-6), generated
 // locally on the TV: the Simkl PIN link never leaves the device.
 // Mask 0 fixed (valid; decoders read the format bits).
 int qrGfMul(int x,int y){int z=0;
  for(int i=7;i>=0;i--){z=(z<<1)^((z>>>7)*0x11D);if(((y>>>i)&1)!=0)z^=x;}
  return z;}
 int[] qrRsDivisor(int deg){int[] res=new int[deg];res[deg-1]=1;int root=1;
  for(int i=0;i<deg;i++){
   for(int j=0;j<res.length;j++){res[j]=qrGfMul(res[j],root);
    if(j+1<res.length)res[j]^=res[j+1];}
   root=qrGfMul(root,0x02);}
  return res;}
 int[] qrRsRemainder(byte[] data,int off,int len,int[] div){
  int[] res=new int[div.length];
  for(int k=0;k<len;k++){int factor=(data[off+k]&0xFF)^res[0];
   System.arraycopy(res,1,res,0,res.length-1);res[res.length-1]=0;
   for(int i=0;i<div.length;i++)res[i]^=qrGfMul(div[i],factor);}
  return res;}
 void qrSet(boolean[][] mod,boolean[][] func,int size,int x,int y,boolean dark){
  if(x>=0&&x<size&&y>=0&&y<size){mod[y][x]=dark;func[y][x]=true;}}
 void qrApp(java.util.List<Integer> bits,int val,int n){
  for(int i=n-1;i>=0;i--)bits.add((val>>>i)&1);}
 Bitmap qrBitmap(String text,int px){
  try{
   int[] eccPer={0,10,16,26,18,24,16},numBlk={0,1,1,1,2,2,4},remBits={0,0,7,7,7,7,7};
   byte[] data=text.getBytes("UTF-8");int ver=0,dataCw=0;
   for(int v=1;v<=6;v++){
    int raw=((16*v+128)*v+64-25)/8;if(v==1)raw=26;
    int dc=raw-eccPer[v]*numBlk[v];
    if(4+8+8*data.length<=dc*8){ver=v;dataCw=dc;break;}}
   if(ver==0)return null;
   // bitstream: mode 0100, length 8, data, terminator, pads
   java.util.List<Integer> bits=new ArrayList<>();
   qrApp(bits,0x4,4);qrApp(bits,data.length,8);
   for(byte b:data)qrApp(bits,b&0xFF,8);
   int cap=dataCw*8;
   qrApp(bits,0,Math.min(4,cap-bits.size()));
   qrApp(bits,0,(8-bits.size()%8)%8);
   int pad=0xEC;
   while(bits.size()<cap){qrApp(bits,pad,8);pad^=0xEC^0x11;}
   byte[] dat=new byte[dataCw];
   for(int i=0;i<dataCw;i++){int by=0;
    for(int j=0;j<8;j++)by=(by<<1)|bits.get(i*8+j);dat[i]=(byte)by;}
   // blocks + interleave
   int nb=numBlk[ver],el=eccPer[ver];
   int raw=((16*ver+128)*ver+64-25)/8;if(ver==1)raw=26;
   int numShort=nb-raw%nb,shortLen=raw/nb;
   byte[][] blocks=new byte[nb][];int k=0;int[] div=qrRsDivisor(el);
   for(int i=0;i<nb;i++){
    int datLen=shortLen-el+(i>=numShort?1:0);
    byte[] block=new byte[shortLen+1];
    System.arraycopy(dat,k,block,0,datLen);
    int[] ecc=qrRsRemainder(dat,k,datLen,div);k+=datLen;
    for(int j=0;j<el;j++)block[block.length-el+j]=(byte)ecc[j];
    blocks[i]=block;}
   java.util.List<Integer> fin=new ArrayList<>();
   for(int i=0;i<blocks[0].length;i++)
    for(int j=0;j<nb;j++)
     if(i!=shortLen-el||j>=numShort){
      int by=blocks[j][i]&0xFF;
      for(int t=7;t>=0;t--)fin.add((by>>>t)&1);}
   for(int i=0;i<remBits[ver];i++)fin.add(0);
   // matrix
   int size=ver*4+17;
   boolean[][] mod=new boolean[size][size],func=new boolean[size][size];
   for(int i=0;i<size;i++){
    qrSet(mod,func,size,6,i,i%2==0);qrSet(mod,func,size,i,6,i%2==0);}
   int[][] finders={{3,3},{size-4,3},{3,size-4}};
   for(int[] f:finders)
    for(int dy=-4;dy<=4;dy++)for(int dx=-4;dx<=4;dx++){
     int dist=Math.max(Math.abs(dx),Math.abs(dy));
     qrSet(mod,func,size,f[0]+dx,f[1]+dy,dist!=2&&dist!=4);}
   if(ver>1){int[] pos={6,size-7};
    for(int a:pos)for(int b:pos){
     if((a==pos[0]&&b==pos[0])||(a==pos[0]&&b==pos[1])||(a==pos[1]&&b==pos[0]))continue;
     for(int dy=-2;dy<=2;dy++)for(int dx=-2;dx<=2;dx++)
      qrSet(mod,func,size,a+dx,b+dy,Math.max(Math.abs(dx),Math.abs(dy))!=1);}}
   Runnable drawFormat=()->{
    int rem=0; // M format bits 0, mask 0
    for(int i=0;i<10;i++)rem=(rem<<1)^((rem>>>9)*0x537);
    int fbits=((0<<10)|rem)^0x5412;
    for(int i=0;i<6;i++)qrSet(mod,func,size,8,i,((fbits>>>i)&1)!=0);
    qrSet(mod,func,size,8,7,((fbits>>>6)&1)!=0);
    qrSet(mod,func,size,8,8,((fbits>>>7)&1)!=0);
    qrSet(mod,func,size,7,8,((fbits>>>8)&1)!=0);
    for(int i=9;i<15;i++)qrSet(mod,func,size,14-i,8,((fbits>>>i)&1)!=0);
    for(int i=0;i<8;i++)qrSet(mod,func,size,size-1-i,8,((fbits>>>i)&1)!=0);
    for(int i=8;i<15;i++)qrSet(mod,func,size,8,size-15+i,((fbits>>>i)&1)!=0);
    qrSet(mod,func,size,8,size-8,true);};
   drawFormat.run();
   int idx=0;
   for(int right=size-1;right>=1;right-=2){
    if(right==6)right=5;
    for(int vert=0;vert<size;vert++)
     for(int j=0;j<2;j++){
      int x=right-j;boolean upward=((right+1)&2)==0;
      int y=upward?size-1-vert:vert;
      if(!func[y][x]){
       int bit=idx<fin.size()?fin.get(idx):0;idx++;
       if((x+y)%2==0)bit^=1;
       mod[y][x]=bit!=0;}}}
   drawFormat.run();
   int quiet=4,total=size+quiet*2;
   Bitmap bmp=Bitmap.createBitmap(px,px,Bitmap.Config.ARGB_8888);
   Canvas cv=new Canvas(bmp);cv.drawColor(Color.WHITE);
   Paint pt=new Paint();pt.setColor(Color.BLACK);pt.setAntiAlias(false);
   float cell=(float)px/total;
   for(int y=0;y<size;y++)for(int x=0;x<size;x++)
    if(mod[y][x])cv.drawRect((x+quiet)*cell,(y+quiet)*cell,
     (x+quiet+1)*cell+0.5f,(y+quiet+1)*cell+0.5f,pt);
   return bmp;
  }catch(Exception e){return null;}
 }
 void simklPinFlow(){
  final String cid=sp.getString("simkl_client","");
  Toast.makeText(this,"Simkl: ζητάω κωδικό σύνδεσης…",Toast.LENGTH_SHORT).show();
  new Thread(()->{
   // AUTH V2 device flow first; V1 PIN as fallback for older apps.
   String r=httpForm("https://api.simkl.com/oauth2/device",
    "client_id="+enc(cid)+"&scope=media%3Aread%20media%3Awrite",null);
   String userCode="",deviceCode="",verifyComplete="",verifyUri="";
   boolean v2=false;long expiresIn=900;int intervalSec=5;
   try{JSONObject o=new JSONObject(r);
    userCode=o.optString("user_code");deviceCode=o.optString("device_code");
    verifyComplete=o.optString("verification_uri_complete");
    verifyUri=o.optString("verification_uri");
    expiresIn=o.optLong("expires_in",900);
    intervalSec=Math.max(3,o.optInt("interval",5));
    v2=!userCode.isEmpty()&&!deviceCode.isEmpty();}catch(Exception e){}
   if(!v2){
    r=httpForm("https://api.simkl.com/oauth/pin?client_id="+enc(cid),null,null);
    try{JSONObject o=new JSONObject(r);userCode=o.optString("user_code");
     verifyComplete=o.optString("verification_uri_complete");
     verifyUri=o.optString("verification_uri");
     if(verifyUri.isEmpty())verifyUri=o.optString("verification_url");
     expiresIn=o.optLong("expires_in",900);
     intervalSec=Math.max(3,o.optInt("interval",5));}catch(Exception e){}}
   if(verifyUri.isEmpty())verifyUri="https://simkl.com/pin";
   if(verifyComplete.isEmpty()&&!userCode.isEmpty())
    verifyComplete=verifyUri+(verifyUri.contains("?")?"&":"?")
     +"user_code="+enc(userCode);
   final String code=userCode,dev=deviceCode,qrUrl=verifyComplete;
   final boolean isV2=v2;final long expSec=expiresIn;
   final int pollSec=intervalSec;
   runOnUiThread(()->{
    if(code.isEmpty()){
     showText("Simkl","Δεν δόθηκε κωδικός σύνδεσης.\nΕλέγξτε το client_id (simkl.com/settings/developer) και το ίντερνετ, και ξαναδοκιμάστε από ⚙ Ρυθμίσεις → Simkl.");
     return;}
    Dialog d=glassDialog();
    LinearLayout root=panelRoot("🎬 Σύνδεση Simkl",
     "ΣΚΑΝΑΡΕΤΕ ΤΟ QR ΜΕ ΤΟ ΚΙΝΗΤΟ · Ή ΒΑΛΤΕ ΤΟΝ PIN");
    LinearLayout cols=row();cols.setGravity(Gravity.CENTER_VERTICAL);
    // QR card (white, quiet zone included in bitmap)
    LinearLayout qrCard=new LinearLayout(this);
    qrCard.setOrientation(LinearLayout.VERTICAL);
    qrCard.setGravity(Gravity.CENTER);
    qrCard.setPadding(dp(14),dp(14),dp(14),dp(10));
    GradientDrawable qg=new GradientDrawable();
    qg.setColor(Color.WHITE);qg.setCornerRadius(dp(18));
    qrCard.setBackground(qg);qrCard.setElevation(12f);
    ImageView qr=new ImageView(this);
    Bitmap bmp=qrBitmap(qrUrl,720);
    if(bmp!=null)qr.setImageBitmap(bmp);
    qr.setContentDescription("QR code σύνδεσης Simkl");
    qrCard.addView(qr,new LinearLayout.LayoutParams(dp(300),dp(300)));
    TextView qrCap=tv("📷 Κάμερα κινητού → σκανάρετε",16,true,Color.rgb(20,30,50));
    qrCap.setGravity(Gravity.CENTER);qrCap.setPadding(6,10,6,2);
    qrCard.addView(qrCap);
    cols.addView(qrCard,new LinearLayout.LayoutParams(-2,-2));
    // Right: PIN fallback + instructions + countdown
    LinearLayout right=new LinearLayout(this);
    right.setOrientation(LinearLayout.VERTICAL);
    LinearLayout.LayoutParams rp2=new LinearLayout.LayoutParams(0,-2,1);
    rp2.setMargins(dp(36),0,0,0);right.setLayoutParams(rp2);
    TextView step1=tv("1) Σκανάρετε το QR με την κάμερα του κινητού.\n"
     +"    Ανοίγει το Simkl με τον κωδικό ήδη συμπληρωμένο.\n"
     +"2) Συνδεθείτε (αν ζητηθεί) και πατήστε «Allow».\n"
     +"3) Η TV συνδέεται μόνη της — μην κλείσετε αυτή την οθόνη.",
     21,false,panelFg());
    step1.setLineSpacing(5f,1.25f);right.addView(step1);
    TextView pinLab=tv("ΧΩΡΙΣ ΚΑΜΕΡΑ — ΚΩΔΙΚΟΣ PIN",14,false,panelMuted());
    pinLab.setLetterSpacing(0.08f);pinLab.setPadding(2,26,2,0);right.addView(pinLab);
    TextView big=tv(code,56,true,panelFg());
    big.setLetterSpacing(0.10f);big.setPadding(0,4,0,2);right.addView(big);
    TextView info=tv("simkl.com/pin → βάλτε τον κωδικό → «Allow»",19,false,panelFg());
    right.addView(info);
    TextView wait=tv("⏳ Αναμονή έγκρισης…",17,false,panelMuted());
    wait.setPadding(2,24,2,2);right.addView(wait);
    cols.addView(right);
    LinearLayout.LayoutParams cp=new LinearLayout.LayoutParams(-1,-2);
    cp.setMargins(0,dp(10),0,0);root.addView(cols,cp);
    View spc=new View(this);root.addView(spc,new LinearLayout.LayoutParams(-1,0,1));
    root.addView(panelFooter(d,null));showPanel(d,root);
    final boolean[] stop={false};
    d.setOnDismissListener(x->stop[0]=true);
    final long deadline=System.currentTimeMillis()+expSec*1000L;
    // countdown on UI thread
    Handler tick=new Handler(Looper.getMainLooper());
    Runnable[] tickRun=new Runnable[1];
    tickRun[0]=()->{
     if(stop[0])return;
     long left=Math.max(0,(deadline-System.currentTimeMillis())/1000);
     wait.setText("⏳ Αναμονή έγκρισης… ο κωδικός ισχύει ακόμη "
      +(left/60)+":"+String.format(Locale.US,"%02d",left%60));
     if(left>0)tick.postDelayed(tickRun[0],1000);};
    tick.post(tickRun[0]);
    new Thread(()->{
     int interval=pollSec*1000;
     while(!stop[0]&&System.currentTimeMillis()<deadline){
      try{Thread.sleep(interval);}catch(Exception e){}
      if(stop[0])break;
      String pr;
      if(isV2)pr=httpForm("https://api.simkl.com/oauth2/token",
       "grant_type=urn%3Aietf%3Aparams%3Aoauth%3Agrant-type%3Adevice_code"
       +"&device_code="+enc(dev)
       +"&client_id="+enc(cid),null);
      else pr=httpForm("https://api.simkl.com/oauth/pin/"
       +enc(code)+"?client_id="+enc(cid),null,null);
      try{JSONObject o=new JSONObject(pr);
       String tok=o.optString("access_token");
       if(!tok.isEmpty()){
        sp.edit().putString("simkl_token",tok)
         .putString("simkl_refresh",o.optString("refresh_token"))
         .putLong("simkl_exp",System.currentTimeMillis()+o.optLong("expires_in",604800)*1000L)
         .putString("simkl_last","σύνδεση "+new SimpleDateFormat("d/M HH:mm",new Locale("el","GR")).format(new Date()))
         .apply();
        runOnUiThread(()->{d.dismiss();
         Toast.makeText(this,"🎬 Simkl συνδεδεμένο ✓",Toast.LENGTH_LONG).show();});
        return;}
       if("slow_down".equals(o.optString("error")))interval+=5000;
       if("expired_token".equals(o.optString("error")))break;
       if("access_denied".equals(o.optString("error"))){
        if(!stop[0])runOnUiThread(()->wait.setText("Η σύνδεση απορρίφθηκε στο κινητό — κλείστε και ξαναδοκιμάστε."));
        return;}
      }catch(Exception e){}
     }
     if(!stop[0])runOnUiThread(()->{wait.setText("Ο κωδικός έληξε — κλείστε και ξαναδοκιμάστε για νέο QR/PIN.");});
    }).start();
   });}).start();
 }
 // ---- Reminders widget: match + personal, notification on time
 List<String[]> reminderRows(){
  List<String[]> out=new ArrayList<>();
  for(String ln:sp.getString("reminders","").split("\n")){
   String[] f=ln.split("\t",-1);if(f.length<4)continue;
   try{if(Long.parseLong(f[0])>System.currentTimeMillis()-3600000L)out.add(f);}catch(Exception e){}}
  Collections.sort(out,(a,b)->Long.compare(Long.parseLong(a[0]),Long.parseLong(b[0])));
  return out;}
 String remindBody(){
  List<String[]> rows=reminderRows();
  if(rows.isEmpty())return "Καμία υπενθύμιση\nOK: νέα υπενθύμιση";
  String[] f=rows.get(0);long start=Long.parseLong(f[0]);
  long mins=Math.max(0,(start-System.currentTimeMillis())/60000);
  String when=mins<60?"σε "+mins+" λεπτά":mins<1440?"σε "+(mins/60)+" ώρες"
   :new SimpleDateFormat("EEE d/M HH:mm",new Locale("el","GR")).format(new Date(start));
  return "⏰ "+f[2]+"\n"+when+(rows.size()>1?" · +"+(rows.size()-1)+" ακόμη":"");}
 void showReminders(){
  List<String[]> rows=reminderRows();
  List<String> items=new ArrayList<>();
  items.add("＋ Νέα υπενθύμιση");
  SimpleDateFormat df=new SimpleDateFormat("EEE d/M HH:mm",new Locale("el","GR"));
  for(String[] f:rows)items.add("⏰ "+df.format(new Date(Long.parseLong(f[0])))+" · "+f[2]
   +(f[3].isEmpty()||f[3].equals("Προσωπική υπενθύμιση")?"":" · 📺 "+f[3])+"  (OK: διαγραφή)");
  showList("Υπενθυμίσεις",items.toArray(new String[0]),w->{
   if(w==0)addReminder();
   else{String[] f=rows.get(w-1);
    StringBuilder keep=new StringBuilder();
    for(String ln:sp.getString("reminders","").split("\n")){
     if(ln.isEmpty())continue;String[] x=ln.split("\t",-1);
     if(x.length>=3&&x[0].equals(f[0])&&x[2].equals(f[2]))continue;
     keep.append(ln).append("\n");}
    sp.edit().putString("reminders",keep.toString()).apply();
    cancelReminder(this,Long.parseLong(f[0]),f[2]);
    if(wRemind!=null)wRemind.setText(remindBody());
    Toast.makeText(this,"Η υπενθύμιση διαγράφηκε",Toast.LENGTH_SHORT).show();}});}
 void addReminder(){
  Dialog d=glassDialog();LinearLayout root=panelRoot("＋ Νέα υπενθύμιση","ΤΙΤΛΟΣ · ΜΕΤΑ ΩΡΑ");
  EditText e=new EditText(this);e.setHint("π.χ. Αγώνας Παναθηναϊκού / Τηλέφωνο…");
  e.setTextSize(22);e.setTextColor(panelFg());e.setHintTextColor(panelMuted());
  e.setPadding(28,22,28,22);e.setSingleLine(true);
  GradientDrawable eg=grad(new int[]{Color.argb(150,16,30,58),Color.argb(140,10,22,46)},24);
  eg.setStroke(1,Color.argb(90,190,220,255));e.setBackground(eg);
  LinearLayout.LayoutParams ep=new LinearLayout.LayoutParams(-1,-2);ep.setMargins(0,20,0,0);
  root.addView(e,ep);
  View spc=new View(this);root.addView(spc,new LinearLayout.LayoutParams(-1,0,1));
  Button next=panelButton("Επόμενο: ώρα ›",v->{
   String title=e.getText().toString().trim();
   if(title.isEmpty()){Toast.makeText(this,"Γράψτε τίτλο υπενθύμισης",Toast.LENGTH_LONG).show();return;}
   d.dismiss();
   showList("Πότε; — "+title,new String[]{"Σε 30 λεπτά","Σε 1 ώρα","Σε 3 ώρες",
    "Σήμερα 21:00","Αύριο 09:00","Αύριο 21:00"},w->{
    Calendar c=Calendar.getInstance();
    if(w==0)c.add(Calendar.MINUTE,30);
    else if(w==1)c.add(Calendar.HOUR_OF_DAY,1);
    else if(w==2)c.add(Calendar.HOUR_OF_DAY,3);
    else if(w==3){c.set(Calendar.HOUR_OF_DAY,21);c.set(Calendar.MINUTE,0);c.set(Calendar.SECOND,0);
     if(c.getTimeInMillis()<=System.currentTimeMillis())c.add(Calendar.DAY_OF_YEAR,1);}
    else if(w==4){c.add(Calendar.DAY_OF_YEAR,1);c.set(Calendar.HOUR_OF_DAY,9);c.set(Calendar.MINUTE,0);c.set(Calendar.SECOND,0);}
    else{c.add(Calendar.DAY_OF_YEAR,1);c.set(Calendar.HOUR_OF_DAY,21);c.set(Calendar.MINUTE,0);c.set(Calendar.SECOND,0);}
    long start=c.getTimeInMillis();
    String keep=sp.getString("reminders","");
    keep+=start+"\t0\t"+title.replace("\t"," ")+"\tΠροσωπική υπενθύμιση\n";
    sp.edit().putString("reminders",keep).apply();
    if(Build.VERSION.SDK_INT>=33&&checkSelfPermission("android.permission.POST_NOTIFICATIONS")!=PackageManager.PERMISSION_GRANTED)
     requestPermissions(new String[]{"android.permission.POST_NOTIFICATIONS"},43);
    scheduleReminder(this,start,0,title,"Προσωπική υπενθύμιση");
    if(wRemind!=null)wRemind.setText(remindBody());
    Toast.makeText(this,"⏰ Υπενθύμιση: "+title+" · "
     +new SimpleDateFormat("EEE d/M HH:mm",new Locale("el","GR")).format(new Date(start)),
     Toast.LENGTH_LONG).show();});});
  root.addView(panelFooter(d,next));showPanel(d,root);
  e.postDelayed(()->e.requestFocus(),120);}

 // v6.5: goal / period / final overlay + top-center clock.
 // Discreet blinking box TOP-LEFT above every app (Netflix
 // etc.) and home, auto-dismiss 12s, not focusable/touchable.
 // Football goal (scorer name + minute from Athletiko event
 // incidents), basketball period-end and halftime, final.
 // Relevant: Greek/favourite teams OR matches in the TV
 // broadcasts programme (right panel source); period alerts
 // only Greek/favourite to avoid EuroLeague spam. Small
 // digital clock top-CENTER in apps + home, with a discreet
 // VPN icon beside it only while a VPN is active. ON/OFF in
 // Settings; one-time "display over other apps" permission.
 // Polls Athletiko every 20 seconds; first poll is baseline.
 static boolean canOverlay(Context ctx){
  return Build.VERSION.SDK_INT<23||android.provider.Settings.canDrawOverlays(ctx);
 }
 static void startGoalService(Context ctx,boolean test){
  try{
   Intent i=new Intent(ctx,GoalOverlayService.class);
   if(test)i.putExtra("test",true);
   if(Build.VERSION.SDK_INT>=26)ctx.startForegroundService(i);
   else ctx.startService(i);
  }catch(Exception e){}
 }

 // ================= v7.51 «Ρύθμιση Muse» (v7.56 name) =================
 // TEST feature, OFF by default for everyone. No account, link or
 // personal data is inside the APK: the user connects his OWN
 // Drive ping-file link from his phone (QR, same pattern as Simkl).
 // The ping file holds only a random id + category + timestamps;
 // the TV shows only a generic message, never any detail.
 static String boubouName(SharedPreferences p){
  String n=p.getString("boubou_name","").trim();
  if(n.isEmpty())return "Muse";
  if(n.length()>30)n=n.substring(0,30).trim();
  return n.isEmpty()?"Muse":n;
 }
 static String boubouCleanName(String raw){
  if(raw==null)return "";
  String n=raw.replaceAll("[\\r\\n\\t]+"," ").trim();
  if(n.length()>30)n=n.substring(0,30).trim();
  return n;
 }
 static int boubouRepeatMin(SharedPreferences p){
  int m=p.getInt("boubou_repeat_min",2);
  return (m==1||m==2||m==5||m==10)?m:2;
 }
 static long boubouRepeatMs(SharedPreferences p){
  return boubouRepeatMin(p)*60000L;
 }
 static boolean boubouOn(SharedPreferences p){
  return p.getBoolean("boubou_on",false)
   &&!p.getString("boubou_url","").isEmpty();
 }
 static String boubouKindText(String k){
  if("approval".equals(k))return "Σας χρειάζεται για μια έγκριση.";
  if("urgent".equals(k))return "Κάτι επείγον χρειάζεται την προσοχή σας.";
  if("strange".equals(k))return "Είδε κάτι περίεργο και σας χρειάζεται.";
  if("test".equals(k))return "Δοκιμή ειδοποίησης — όλα καλά.";
  return "Σας χρειάζεται.";
 }
 static String boubouKindLabel(String k){
  if("approval".equals(k))return "για έγκριση";
  if("urgent".equals(k))return "επείγον";
  if("strange".equals(k))return "περίεργο";
  if("test".equals(k))return "δοκιμή";
  return "γενικό μήνυμα";
 }
 // Accept a Drive share link or a bare file id; store only the
 // plain download URL. Anything else is rejected.
 static String normalizeBoubouUrl(String raw){
  if(raw==null)return "";
  String v=raw.trim();
  String id="";
  java.util.regex.Matcher m=java.util.regex.Pattern
   .compile("(?:/d/|[?&]id=)([A-Za-z0-9_-]{20,})").matcher(v);
  if(v.contains("drive.google.")||v.contains("drive.usercontent.google.")){
   if(m.find())id=m.group(1);
  }else if(v.matches("[A-Za-z0-9_-]{20,}"))id=v;
  if(id.isEmpty())return "";
  return "https://drive.google.com/uc?export=download&id="+id;
 }
 void boubouKick(){
  try{
   Intent i=new Intent(this,GoalOverlayService.class);
   i.putExtra("boubouNow",true);
   if(Build.VERSION.SDK_INT>=26)startForegroundService(i);
   else startService(i);
  }catch(Exception e){}
 }
 void boubouDialog(){
  boolean on=sp.getBoolean("boubou_on",false);
  boolean linked=!sp.getString("boubou_url","").isEmpty();
  boolean sound=sp.getBoolean("boubou_sound",false);
  String pendId=sp.getString("boubou_pending_id","");
  long pendExp=sp.getLong("boubou_pending_exp",0);
  boolean pend=!pendId.isEmpty()&&(pendExp<=0||pendExp>System.currentTimeMillis());
  String pendKind=sp.getString("boubou_pending_kind","");
  String[] items={
   pend?"🔔 Εκκρεμής ειδοποίηση ("+boubouKindLabel(pendKind)+") — πατήστε: Το είδα ✓"
       :"🔔 Καμία εκκρεμής ειδοποίηση",
   (on?"✓ ":"")+"🔔 Ειδοποίηση Muse: ON",
   (!on?"✓ ":"")+"🔔 Ειδοποίηση Muse: OFF",
   "✏ Όνομα βοηθού: "+boubouName(sp),
   "⏱ Επανάληψη αν δεν απαντήσετε: "+boubouRepeatMin(sp)
    +(boubouRepeatMin(sp)==1?" λεπτό":" λεπτά"),
   (sound?"✓ ":"")+"🔊 Ήχος ειδοποίησης: ON",
   (!sound?"✓ ":"")+"🔇 Ήχος ειδοποίησης: OFF (προεπιλογή)",
   linked?"📱 Αλλαγή link / ονόματος από κινητό (QR)":"📱 Σύνδεση link από κινητό (QR)",
   "▶ Δοκιμή ειδοποίησης εδώ",
   "ℹ Κατάσταση / πώς δουλεύει",
   linked?"✕ Αφαίρεση link":"✕ Αφαίρεση link (δεν υπάρχει)"};
  showListPretty("🔔 Ρύθμιση Muse","ΕΙΔΟΠΟΙΗΣΗ · ΟΝΟΜΑ ΒΟΗΘΟΥ · ΕΠΑΝΑΛΗΨΗ",items,w->{
   if(w==0){
    if(pend){
     sp.edit().putString("boubou_seen_id",pendId)
      .remove("boubou_pending_id").remove("boubou_pending_kind")
      .putLong("boubou_snooze_until",0).putLong("boubou_cycle_at",0).apply();
     Toast.makeText(this,"✓ Σημειώθηκε: το είδατε",Toast.LENGTH_SHORT).show();
    }
    boubouDialog();
   }else if(w==1){
    if(!linked){boubouPhoneLink();return;}
    sp.edit().putBoolean("boubou_on",true).apply();
    startGoalService(this,false);boubouKick();
    Toast.makeText(this,"🔔 Ειδοποίηση Muse: ON",Toast.LENGTH_LONG).show();
    boubouDialog();
   }else if(w==2){
    sp.edit().putBoolean("boubou_on",false).apply();
    if(!sp.getBoolean("goalalerts",false)&&!pillWanted(sp)){
     try{stopService(new Intent(this,GoalOverlayService.class));}catch(Exception e){}}
    Toast.makeText(this,"🔔 Ειδοποίηση Muse: OFF",Toast.LENGTH_SHORT).show();
    boubouDialog();
   }else if(w==3)boubouNameDialog();
   else if(w==4)boubouRepeatDialog();
   else if(w==5||w==6){
    sp.edit().putBoolean("boubou_sound",w==5).apply();boubouDialog();
   }else if(w==7)boubouPhoneLink();
   else if(w==8){
    sp.edit().putString("boubou_pending_id","test-"+System.currentTimeMillis())
     .putString("boubou_pending_kind","test")
     .putLong("boubou_pending_exp",System.currentTimeMillis()+30L*60L*1000L)
     .putLong("boubou_snooze_until",0).putLong("boubou_cycle_at",0).apply();
    boubouShowNow(true);
   }else if(w==9){
    long at=sp.getLong("boubou_status_at",0);
    String when=at>0?new SimpleDateFormat("dd/MM HH:mm").format(new Date(at)):"—";
    showText("🔔 Ρύθμιση Muse",
     "Κατάσταση: "+(on?"ON":"OFF")+" · link: "+(linked?"συνδεδεμένο ✓":"δεν συνδέθηκε")
     +" · όνομα βοηθού: "+boubouName(sp)
     +" · επανάληψη: "+boubouRepeatMin(sp)+" λεπτά"
     +" · ήχος: "+(sound?"ON":"OFF")
     +"\nΤελευταίος έλεγχος: "+when+" ("+sp.getString("boubou_status","—")+")\n\n"
     +"Πώς δουλεύει: όταν ο βοηθός σας σας χρειάζεται για έγκριση, ή δει κάτι "
     +"περίεργο/επείγον (π.χ. απάντηση email), αφήνει ένα μικρό σημάδι σε "
     +"δικό σας αρχείο στο Google Drive. Ο Launcher το ελέγχει περίπου κάθε "
     +"λεπτό και βγάζει μικρό διακριτικό πλαίσιο στο κέντρο, κάτω από την "
     +"μπάρα με την ώρα, που "
     +"αναβοσβήνει απαλά, χωρίς ήχο (εκτός αν τον ανοίξετε), χωρίς να "
     +"παίρνει το τηλεχειριστήριο· φεύγει μόνο του σε λίγα δευτερόλεπτα. "
     +"Σβήνει μόνη της μετά από 1 λεπτό και, αν δεν απαντήσετε στο "
     +"κινητό, ξαναβγαίνει ανά "+boubouRepeatMin(sp)+" λεπτά (το διαλέγετε "
     +"από «Επανάληψη αν δεν απαντήσετε»: 1, 2, 5 ή 10) μέχρι να απαντήσετε ή να λήξει "
     +"(6 ώρες). Δεν χρειάζεται να μπαίνετε εδώ· το «Το είδα» μένει "
     +"μόνο σαν επιλογή.\n\n"
     +"Στην TV φαίνεται μόνο γενικό μήνυμα, ποτέ προσωπικά στοιχεία ή "
     +"περιεχόμενο. Το link δεν είναι μέσα στην εφαρμογή· το συνδέετε εσείς "
     +"από το κινητό σας και μπορείτε να το αφαιρέσετε όποτε θέλετε. "
     +"Κλειστή από προεπιλογή για όλους. Το όνομα βοηθού είναι προεπιλογή "
     +"«Muse»· βάζετε το όνομα του δικού σας βοηθού από κινητό με QR ή εδώ "
     +"στην TV, και η ειδοποίηση γράφει «Η <όνομα> σε θέλει».");
   }else if(w==10){
    sp.edit().remove("boubou_url").putBoolean("boubou_on",false).remove("boubou_pending_id").remove("boubou_pending_kind").putLong("boubou_cycle_at",0).apply();
    Toast.makeText(this,"Το link αφαιρέθηκε, η ειδοποίηση έκλεισε",Toast.LENGTH_LONG).show();
    boubouDialog();
   }
  });
 }
 // v7.52: NO big dialog any more (user: a match-ending Nunn
 // three must never be covered by a full-screen message).
 // Small discreet top-right frame for ~14s, gentle pulse, no
 // sound by default, never steals focus/remote; then it leaves
 // and the 🔔 next to the top clock keeps gently pulsing until
 // marked «Το είδα» in Settings (or by tapping the bell on
 // home). Pending re-shows the small frame on return home
 // (>=3min since last show) and every 15min from the service.
 boolean boubouDlgShown=false;
 final Handler boubouHandler=new Handler(Looper.getMainLooper());
 final Runnable boubouWatchRun=new Runnable(){public void run(){
  maybeBoubouDialog();
  boubouHandler.postDelayed(this,boubouPending(sp)?10000:20000);
 }};
 void startBoubouWatch(){
  boubouHandler.removeCallbacks(boubouWatchRun);
  boubouHandler.postDelayed(boubouWatchRun,6000);
 }
 void boubouShowNow(boolean force){
  if(!boubouPending(sp))return;
  long now=System.currentTimeMillis();
  // v7.54 cycle: show, all off at +1min, repeat at +2min
  // from the previous show start while still pending.
  long cyc=sp.getLong("boubou_cycle_at",0);
  if(!force&&cyc>0&&now-cyc<boubouRepeatMs(sp))return;
  sp.edit().putLong("boubou_last_shown",now)
   .putLong("boubou_cycle_at",now)
   .putLong("boubou_snooze_until",0).apply();
  if(canOverlay(this)){
   try{
    Intent i=new Intent(this,GoalOverlayService.class);
    i.putExtra("boubouShow",true);
    if(Build.VERSION.SDK_INT>=26)startForegroundService(i);
    else startService(i);
    return;
   }catch(Exception e){}
  }
  boubouSmallHome();
 }
 // Fallback when overlay permission is missing: same small
 // centre frame below the top time bar, non-focusable.
 View boubouHomeView=null;
 void boubouSmallHome(){
  if(!homeForeground||isFinishing()||boubouHomeView!=null)return;
  String kind=sp.getString("boubou_pending_kind","");
  TextView t=new TextView(this);
  t.setText("🔔 Η "+boubouName(sp)+" σε θέλει\n"+boubouKindLabel(kind)+" · δείτε το κινητό");
  t.setTextSize(17);t.setTextColor(Color.rgb(230,243,236));
  t.setTypeface(Typeface.DEFAULT_BOLD);t.setLineSpacing(3f,1.18f);
  t.setShadowLayer(dp(6),0,dp(2),Color.argb(160,16,90,60));
  t.setPadding(dp(22),dp(14),dp(22),dp(14));
  t.setMaxWidth(dp(400));t.setGravity(Gravity.CENTER);t.setFocusable(false);t.setClickable(false);
  GradientDrawable g=grad(new int[]{Color.argb(232,16,42,36),Color.argb(232,10,22,26)},dp(20));
  g.setStroke(dp(2),Color.argb(210,82,220,170));
  t.setBackground(g);t.setElevation(dp(12));
  try{
   FrameLayout decor=(FrameLayout)getWindow().getDecorView();
   FrameLayout.LayoutParams lp=new FrameLayout.LayoutParams(-2,-2);
   lp.gravity=Gravity.TOP|Gravity.CENTER_HORIZONTAL;lp.setMargins(dp(16),dp(40),dp(16),0);
   decor.addView(t,lp);boubouHomeView=t;
   try{
    android.animation.ObjectAnimator an=android.animation.ObjectAnimator
     .ofFloat(t,"alpha",1f,0.72f);
    an.setDuration(950);
    an.setRepeatMode(android.animation.ValueAnimator.REVERSE);
    an.setRepeatCount(android.animation.ValueAnimator.INFINITE);
    an.setInterpolator(new android.view.animation.AccelerateDecelerateInterpolator());
    an.start();
    boubouHandler.postDelayed(()->{
     try{an.cancel();}catch(Exception e){}
     try{decor.removeView(t);}catch(Exception e){}
     if(boubouHomeView==t)boubouHomeView=null;
    },14000);
   }catch(Exception e){}
  }catch(Exception e){boubouHomeView=null;}
 }
 void maybeBoubouDialog(){
  if(!homeForeground||isFinishing())return;
  String id=sp.getString("boubou_pending_id","");
  if(id.isEmpty())return;
  long now=System.currentTimeMillis();
  long exp=sp.getLong("boubou_pending_exp",0);
  if(exp>0&&exp<now){
   sp.edit().remove("boubou_pending_id").remove("boubou_pending_kind")
    .putLong("boubou_cycle_at",0).apply();
   return;
  }
  // repeat cycle while home (2min from previous show start)
  boubouShowNow(false);
 }
 void boubouRepeatDialog(){
  final int[] mins={1,2,5,10};
  int cur=boubouRepeatMin(sp);
  String[] items=new String[mins.length];
  for(int i=0;i<mins.length;i++)
   items[i]=(mins[i]==cur?"✓ ":"")+"⏱ Κάθε "+mins[i]
    +(mins[i]==1?" λεπτό":" λεπτά")+(mins[i]==2?" (προεπιλογή)":"");
  showListPretty("⏱ Επανάληψη αν δεν απαντήσετε","ΣΒΗΝΕΙ ΣΤΟ 1 ΛΕΠΤΟ · ΞΑΝΑΒΓΑΙΝΕΙ ΑΝ ΔΕΝ ΑΠΑΝΤΗΣΕΤΕ",items,w->{
   sp.edit().putInt("boubou_repeat_min",mins[w]).apply();
   Toast.makeText(this,"⏱ Επανάληψη: κάθε "+mins[w]
    +(mins[w]==1?" λεπτό":" λεπτά"),Toast.LENGTH_LONG).show();
   boubouDialog();
  });
 }
 void boubouNameDialog(){
  showListPretty("✏ Όνομα βοηθού: "+boubouName(sp),"ΤΟ ΟΝΟΜΑ ΤΟΥ ΔΙΚΟΥ ΣΑΣ ΒΟΗΘΟΥ",new String[]{
   "📱 Αλλαγή ονόματος από κινητό (QR)",
   "⌨ Επεξεργασία ονόματος στην TV",
   "↩ Προεπιλογή «Muse»"},w->{
   if(w==0)boubouPhoneLink();
   else if(w==1)boubouManualName();
   else{
    sp.edit().remove("boubou_name").apply();
    Toast.makeText(this,"✏ Όνομα βοηθού: Muse",Toast.LENGTH_SHORT).show();
    boubouDialog();
   }
  });
 }
 void boubouManualName(){
  Dialog d=glassDialog();LinearLayout root=panelRoot("✏ Όνομα βοηθού",
   "ΟΝΟΜΑ ΤΟΥ ΔΙΚΟΥ ΣΑΣ ΒΟΗΘΟΥ");
  TextView info=tv("Γράψτε το όνομα του βοηθού σας. Η ειδοποίηση θα γράφει "
   +"«Η <όνομα> σε θέλει». Κενό = προεπιλογή «Muse».\n"
   +"Προτιμήστε την αλλαγή από κινητό με QR, χωρίς πληκτρολόγηση εδώ.",
   18,false,panelFg());
  info.setLineSpacing(4f,1.2f);info.setPadding(10,18,10,10);root.addView(info);
  EditText e=new EditText(this);e.setHint("Όνομα βοηθού…");e.setTextSize(20);
  e.setText(boubouName(sp));e.setSelectAllOnFocus(true);
  e.setTextColor(panelFg());e.setHintTextColor(panelMuted());e.setPadding(28,20,28,20);
  GradientDrawable eg=grad(new int[]{Color.argb(150,16,30,58),Color.argb(140,10,22,46)},24);
  eg.setStroke(1,Color.argb(90,190,220,255));e.setBackground(eg);
  LinearLayout.LayoutParams ep=new LinearLayout.LayoutParams(-1,-2);ep.setMargins(0,16,0,0);
  root.addView(e,ep);
  Button save=panelButton("Αποθήκευση",v->{
   String n=boubouCleanName(e.getText().toString());
   if(n.isEmpty())sp.edit().remove("boubou_name").apply();
   else sp.edit().putString("boubou_name",n).apply();
   d.dismiss();
   Toast.makeText(this,"✏ Όνομα βοηθού: "+boubouName(sp),Toast.LENGTH_LONG).show();
   boubouDialog();});
  View spc=new View(this);root.addView(spc,new LinearLayout.LayoutParams(-1,0,1));
  root.addView(panelFooter(d,save));showPanel(d,root);
  e.postDelayed(()->e.requestFocus(),120);}
 // Connect the ping link FROM THE PHONE (QR + one-time local form,
 // same Wi-Fi, random token, 5-minute expiry), like Simkl client_id.
 ServerSocket boubouSrv=null;
 void boubouPhoneLink(){
  Dialog d=glassDialog();LinearLayout root=panelRoot("🔔 Ρύθμιση Muse από κινητό",
   "ΧΩΡΙΣ ΠΛΗΚΤΡΟΛΟΓΗΣΗ ΣΤΗΝ TV · ΙΔΙΟ WI-FI");
  final TextView status=tv("Ετοιμάζω σύνδεσμο για το κινητό…",19,true,panelFg());
  status.setLineSpacing(4f,1.2f);status.setPadding(10,14,10,6);
  final LinearLayout body=row();body.setGravity(Gravity.CENTER_VERTICAL);
  root.addView(body,new LinearLayout.LayoutParams(-1,0,1));
  root.addView(status);
  Button manual=panelButton("Πληκτρολόγηση στην TV",v->{d.dismiss();boubouManualLink();});
  root.addView(panelFooter(d,manual));
  final boolean[] done={false};
  d.setOnDismissListener(dg->{done[0]=true;
   try{if(boubouSrv!=null)boubouSrv.close();}catch(Exception e){}boubouSrv=null;});
  showPanel(d,root);
  final String ip=lanIp();
  if(ip==null){status.setText("Δεν βρέθηκε τοπικό δίκτυο (Wi-Fi). Συνδέστε την TV στο ίδιο Wi-Fi με το κινητό και ξαναδοκιμάστε, ή πατήστε «Πληκτρολόγηση στην TV».");return;}
  final String token=UUID.randomUUID().toString().replace("-","").substring(0,16);
  new Thread(()->{
   try{
    final ServerSocket srv=new ServerSocket(0);
    boubouSrv=srv;srv.setSoTimeout(1000);
    final int port=srv.getLocalPort();
    final String url="http://"+ip+":"+port+"/?t="+token;
    runOnUiThread(()->{
     if(done[0])return;
     ImageView qr=new ImageView(this);
     Bitmap bmp=qrBitmap(url,720);
     if(bmp!=null)qr.setImageBitmap(bmp);
     qr.setContentDescription("QR ρύθμισης Muse από κινητό");
     GradientDrawable card=new GradientDrawable();card.setColor(Color.WHITE);
     card.setCornerRadius(28);qr.setBackground(card);qr.setPadding(18,18,18,18);
     body.addView(qr,new LinearLayout.LayoutParams(dp(290),dp(290)));
     TextView info=tv("1) Στο κινητό αντιγράψτε το link του αρχείου ειδοποίησης που σας έστειλε ο βοηθός σας (παρατεταμένο πάτημα → Αντιγραφή).\n"
      +"2) Σκανάρετε αυτό το QR με την κάμερα του κινητού.\n"
      +"3) Επικολλήστε το link στη φόρμα, γράψτε προαιρετικά και το όνομα βοηθού, και πατήστε «Αποστολή στην TV».\n"
      +"Για αλλαγή μόνο ονόματος, αφήστε το link κενό και στείλτε μόνο το όνομα.\n\n"
      +"Ο σύνδεσμος ισχύει μία φορά, για 5 λεπτά, μόνο στο τοπικό σας Wi-Fi.\n\n"+url,
      18,false,panelFg());
     info.setLineSpacing(4f,1.18f);info.setPadding(28,10,10,10);
     body.addView(info,new LinearLayout.LayoutParams(0,-2,1));
     status.setText("⏳ Περιμένω link / όνομα από το κινητό…");});
    long deadline=System.currentTimeMillis()+5*60*1000L;
    while(!done[0]&&System.currentTimeMillis()<deadline){
     Socket sock=null;
     try{sock=srv.accept();}catch(Exception e){continue;}
     try{
      sock.setSoTimeout(5000);
      InputStream in=sock.getInputStream();
      ByteArrayOutputStream hb=new ByteArrayOutputStream();
      int b;String head="";
      while((b=in.read())!=-1){hb.write(b);
       if(hb.size()>16384)break;
       head=hb.toString("UTF-8");
       if(head.endsWith("\r\n\r\n"))break;}
      String first=head.split("\r\n")[0];
      int clen=0;
      for(String ln:head.split("\r\n"))
       if(ln.toLowerCase(Locale.US).startsWith("content-length:"))
        try{clen=Integer.parseInt(ln.substring(15).trim());}catch(Exception e){}
      String reqBody="";
      if(clen>0&&clen<8192){byte[] buf=new byte[clen];int got=0;
       while(got<clen){int r=in.read(buf,got,clen-got);if(r<0)break;got+=r;}
       reqBody=new String(buf,0,got,"UTF-8");}
      boolean tokOk=first.contains("t="+token);
      String html;int code=200;
      if(!tokOk){code=403;html=boubouFormPage("Ο σύνδεσμος έληξε ή δεν είναι έγκυρος. Ξανανοίξτε τη σύνδεση link στην TV για νέο QR.",token,false);}
      else if(first.startsWith("POST")){
       String val="",nm="";
       for(String pair:reqBody.split("&")){
        String[] kv=pair.split("=",2);
        if(kv.length==2&&kv[0].equals("url"))
         val=URLDecoder.decode(kv[1],"UTF-8").trim();
        if(kv.length==2&&kv[0].equals("name"))
         nm=boubouCleanName(URLDecoder.decode(kv[1],"UTF-8"));}
       String norm=normalizeBoubouUrl(val);
       if(!norm.isEmpty()||!nm.isEmpty()){
        SharedPreferences.Editor ed=sp.edit();
        if(!norm.isEmpty())ed.putString("boubou_url",norm).putBoolean("boubou_on",true);
        if(!nm.isEmpty())ed.putString("boubou_name",nm);
        ed.apply();
        html=boubouFormPage(norm.isEmpty()
         ?"✅ Το όνομα βοηθού στάλθηκε στην TV. Κοιτάξτε την τηλεόραση."
         :"✅ Το link στάλθηκε στην TV και η ειδοποίηση άνοιξε. Κοιτάξτε την τηλεόραση.",token,true);
        writeHttp(sock,200,html);
        done[0]=true;
        final boolean linkSent=!norm.isEmpty();
        runOnUiThread(()->{try{d.dismiss();}catch(Exception e){}
         Toast.makeText(this,linkSent?"🔔 Link ειδοποίησης συνδέθηκε ✓"
          :"✏ Όνομα βοηθού: "+boubouName(sp),Toast.LENGTH_LONG).show();
         if(linkSent){startGoalService(this,false);boubouKick();}
         else boubouDialog();});
        break;
       }else html=boubouFormPage("Συμπληρώστε το link του αρχείου ειδοποίησης ή μόνο το όνομα βοηθού, και πατήστε ξανά αποστολή.",token,false);
      }else html=boubouFormPage("",token,false);
      writeHttp(sock,code,html);
     }catch(Exception e){}finally{try{sock.close();}catch(Exception e){}}
    }
    try{srv.close();}catch(Exception e){}
    if(!done[0])runOnUiThread(()->{
     if(!done[0])status.setText("⌛ Ο σύνδεσμος έληξε (5 λεπτά). Κλείστε και ξανανοίξτε τη σύνδεση link για νέο QR.");});
   }catch(Exception e){
    runOnUiThread(()->status.setText("Δεν ξεκίνησε η τοπική φόρμα. Δοκιμάστε «Πληκτρολόγηση στην TV»."));
   }
  }).start();
 }
 String boubouFormPage(String msg,String token,boolean donePage){
  return "<!doctype html><html lang=\"el\"><head><meta charset=\"utf-8\">"
   +"<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
   +"<title>Ρύθμιση Muse → TV</title><style>"
   +"body{font-family:system-ui,sans-serif;background:#0b1220;color:#e8eef7;margin:0;padding:24px}"
   +"h1{font-size:24px} p{line-height:1.5;color:#b9c7dd}"
   +"input{width:100%;box-sizing:border-box;font-size:18px;padding:16px;border-radius:14px;"
   +"border:1px solid #33415e;background:#16233f;color:#fff;margin:14px 0}"
   +"button{width:100%;font-size:20px;font-weight:700;padding:16px;border:0;border-radius:14px;"
   +"background:#2563eb;color:#fff} .msg{background:#16233f;border-radius:14px;padding:16px}"
   +"</style></head><body><h1>🔔 Ρύθμιση Muse</h1>"
   +(msg.isEmpty()?"":"<p class=\"msg\">"+msg+"</p>")
   +(donePage?"":"<p>Επικολλήστε το link του αρχείου ειδοποίησης που σας έστειλε "
     +"ο βοηθός σας και, προαιρετικά, το όνομά του. Για αλλαγή μόνο ονόματος, "
     +"αφήστε το link κενό. Θα πάνε μόνο στην TV σας, στο τοπικό Wi-Fi.</p>"
     +"<form method=\"POST\" action=\"/save?t="+token+"\">"
     +"<input name=\"url\" autocomplete=\"off\" autocapitalize=\"none\" spellcheck=\"false\" "
     +"placeholder=\"Επικόλληση link εδώ (κενό για αλλαγή μόνο ονόματος)\">"
     +"<input name=\"name\" autocomplete=\"off\" maxlength=\"30\" "
     +"placeholder=\"Όνομα βοηθού (προαιρετικό)\">"
     +"<button type=\"submit\">Αποστολή στην TV</button></form>")
   +"</body></html>";}
 void boubouManualLink(){
  Dialog d=glassDialog();LinearLayout root=panelRoot("🔔 Ρύθμιση Muse — link",
   "ΧΕΙΡΟΚΙΝΗΤΗ ΕΙΣΑΓΩΓΗ");
  TextView info=tv("Επικολλήστε ή πληκτρολογήστε το link του αρχείου ειδοποίησης.\n"
   +"Προτιμήστε την εισαγωγή από κινητό με QR, χωρίς πληκτρολόγηση εδώ.",
   18,false,panelFg());
  info.setLineSpacing(4f,1.2f);info.setPadding(10,18,10,10);root.addView(info);
  EditText e=new EditText(this);e.setHint("Link αρχείου ειδοποίησης…");e.setTextSize(20);
  e.setTextColor(panelFg());e.setHintTextColor(panelMuted());e.setPadding(28,20,28,20);
  GradientDrawable eg=grad(new int[]{Color.argb(150,16,30,58),Color.argb(140,10,22,46)},24);
  eg.setStroke(1,Color.argb(90,190,220,255));e.setBackground(eg);
  LinearLayout.LayoutParams ep=new LinearLayout.LayoutParams(-1,-2);ep.setMargins(0,16,0,0);
  root.addView(e,ep);
  Button save=panelButton("Σύνδεση",v->{
   String norm=normalizeBoubouUrl(e.getText().toString());
   if(norm.isEmpty()){Toast.makeText(this,"Το link δεν φαίνεται σωστό",Toast.LENGTH_LONG).show();return;}
   sp.edit().putString("boubou_url",norm).putBoolean("boubou_on",true).apply();
   d.dismiss();startGoalService(this,false);boubouKick();
   Toast.makeText(this,"🔔 Link ειδοποίησης συνδέθηκε ✓",Toast.LENGTH_LONG).show();});
  View spc=new View(this);root.addView(spc,new LinearLayout.LayoutParams(-1,0,1));
  root.addView(panelFooter(d,save));showPanel(d,root);
  e.postDelayed(()->e.requestFocus(),120);}

 // v7.58: anonymous user feedback. Private, no personal data on
 // either side: the form asks only app/version/kind/message, no
 // name/email/account, and no owner name/email is shown anywhere.
 // Mechanism chosen: Google Form (collect-email OFF, no sign-in,
 // responses private to the form owner, owner address not shown
 // to respondents). FEEDBACK_FORM_URL is filled once the form is
 // created; until then the screen says the form is being prepared
 // and the link can be connected from a phone by QR (same local
 // one-time form pattern as Simkl/Muse), stored only on this TV.
 static final String FEEDBACK_FORM_URL="https://docs.google.com/forms/d/e/1FAIpQLSdqMh1aVowPETVZCe5akf87Hpb_H30ShMCN03bUf4mFzFautw/viewform";
 static final String FEEDBACK_ENTRY_APP="1215245697";
 static final String FEEDBACK_ENTRY_VERSION="2025403329";
 String appVersionName(){try{return getPackageManager().getPackageInfo(getPackageName(),0).versionName;}catch(Exception e){return "7.75";}}
 String feedbackUrl(){
  String u=FEEDBACK_FORM_URL;
  if(u.isEmpty())return "";
  if(!FEEDBACK_ENTRY_APP.isEmpty()&&u.contains("docs.google.com/forms")){
   String sep=u.contains("?")?"&":"?";
   u+=sep+"usp=pp_url&entry."+FEEDBACK_ENTRY_APP+"=Greek+TV+Launcher";
   if(!FEEDBACK_ENTRY_VERSION.isEmpty())
    u+="&entry."+FEEDBACK_ENTRY_VERSION+"="+appVersionName();
  }
  return u;
 }
 void feedbackDialog(){
  String url=feedbackUrl();
  Dialog d=glassDialog();
  LinearLayout root=panelRoot("💬 Πες μας τη γνώμη σου",
   "ΑΝΩΝΥΜΑ · ΧΩΡΙΣ ΣΤΟΙΧΕΙΑ · ΑΠΟ ΤΟ ΚΙΝΗΤΟ");
  LinearLayout body=row();body.setGravity(Gravity.CENTER_VERTICAL);
  root.addView(body,new LinearLayout.LayoutParams(-1,0,1));
  TextView info=tv(url.isEmpty()
   ?"Ανώνυμα, χωρίς στοιχεία. Γράψε από το κινητό σου λάθος ή ιδέα.\n\n"
    +"Η φόρμα ετοιμάζεται. Σύντομα θα εμφανιστεί εδώ QR για να "
    +"σκανάρεις με το κινητό και να γράψεις άνετα από εκεί, χωρίς "
    +"πληκτρολόγηση στην TV.\n\n"
    +"Δεν ζητάμε όνομα, email ή λογαριασμό, και δεν φαίνεται κανένα "
    +"προσωπικό στοιχείο. Μόνο εφαρμογή, έκδοση, είδος (λάθος ή "
    +"βελτίωση) και το μήνυμά σου. Τα μηνύματα μένουν ιδιωτικά."
   :"Ανώνυμα, χωρίς στοιχεία. Γράψε από το κινητό σου λάθος ή ιδέα.\n\n"
    +"1) Σκανάρετε αυτό το QR με την κάμερα του κινητού.\n"
    +"2) Γράψτε στη φόρμα τι είδατε ή τι προτείνετε.\n"
    +"3) Πατήστε Υποβολή. Τέλος.\n\n"
    +"Δεν ζητάμε όνομα, email ή λογαριασμό, και δεν φαίνεται κανένα "
    +"προσωπικό στοιχείο. Εφαρμογή και έκδοση μπαίνουν μόνες τους· εσείς γράφετε μόνο είδος (λάθος ή "
    +"βελτίωση) και το μήνυμά σας. Τα μηνύματα μένουν ιδιωτικά και "
    +"δεν απαντάμε προσωπικά — η διόρθωση έρχεται με την επόμενη έκδοση.",
   19,false,panelFg());
  info.setLineSpacing(4f,1.2f);info.setPadding(28,10,10,10);
  if(!url.isEmpty()){
   ImageView qr=new ImageView(this);
   Bitmap bmp=qrBitmap(url,720);
   if(bmp!=null)qr.setImageBitmap(bmp);
   qr.setContentDescription("QR ανώνυμης φόρμας γνώμης χρηστών");
   GradientDrawable card=new GradientDrawable();card.setColor(Color.WHITE);
   card.setCornerRadius(28);qr.setBackground(card);qr.setPadding(18,18,18,18);
   body.addView(qr,new LinearLayout.LayoutParams(dp(300),dp(300)));
  }
  body.addView(info,new LinearLayout.LayoutParams(0,-2,1));
  root.addView(panelFooter(d,null));
  showPanel(d,root);
 }
 // v7.62: mobile user guide, public page (GitHub Pages, free,
 // anyone with the link can read it, no personal data), QR in
 // Settings so nothing is typed on TV. Feedback button on the
 // page opens the same anonymous form, app prefilled.
 static final String GUIDE_URL="https://0ur910s-wq.github.io/vas-fdroid/greek-tv-launcher-odigos.html";
 void guideDialog(){
  Dialog d=glassDialog();
  LinearLayout root=panelRoot("📖 Οδηγός χρήσης",
   "ΣΤΟ ΚΙΝΗΤΟ · ΡΥΘΜΙΣΕΙΣ · ΤΙ ΚΑΝΕΙ ΚΑΘΕ ΠΡΟΣΘΕΤΟ");
  LinearLayout body=row();body.setGravity(Gravity.CENTER_VERTICAL);
  root.addView(body,new LinearLayout.LayoutParams(-1,0,1));
  ImageView qr=new ImageView(this);
  Bitmap bmp=qrBitmap(GUIDE_URL,720);
  if(bmp!=null)qr.setImageBitmap(bmp);
  qr.setContentDescription("QR οδηγού χρήσης για κινητό");
  GradientDrawable card=new GradientDrawable();card.setColor(Color.WHITE);
  card.setCornerRadius(28);qr.setBackground(card);qr.setPadding(18,18,18,18);
  body.addView(qr,new LinearLayout.LayoutParams(dp(300),dp(300)));
  TextView info=tv("Σκανάρετε αυτό το QR με την κάμερα του κινητού.\n\n"
   +"Ανοίγει ο οδηγός χρήσης στο κινητό: τι κάνει κάθε ρύθμιση "
   +"και κάθε πρόσθετο, επιγραμματικά, με μεγάλα γράμματα και "
   +"ανοιχτή/σκούρα εμφάνιση.\n\n"
   +"Στο τέλος του οδηγού υπάρχει κουμπί για σχόλια, λάθη και "
   +"προτάσεις, ανώνυμα, χωρίς στοιχεία.",19,false,panelFg());
  info.setLineSpacing(4f,1.2f);info.setPadding(28,10,10,10);
  body.addView(info,new LinearLayout.LayoutParams(0,-2,1));
  root.addView(panelFooter(d,null));
  showPanel(d,root);
 }
 void goalAlertsDialog(){
  boolean on=sp.getBoolean("goalalerts",false);
  boolean clk=sp.getBoolean("clockoverlay",true);
  String[] items={
   (on?"✓ ":"")+"⚽ Ειδοποιήσεις γκολ/περιόδου/τελικού: ON",
   (!on?"✓ ":"")+"⚽ Ειδοποιήσεις γκολ/περιόδου/τελικού: OFF",
   (clk?"✓ ":"")+"🕐 Ρολόι πάνω μέση (+ VPN): ON",
   (!clk?"✓ ":"")+"🕐 Ρολόι πάνω μέση (+ VPN): OFF",
   "▶ Δοκιμή ειδοποίησης (αριστερά, αναβοσβήνει)",
   "ℹ Πώς δουλεύει"};
  showList("Ειδοποιήσεις γκολ / περιόδου / τελικού",items,w->{
   if(w==0||w==2){
    if(w==0)sp.edit().putBoolean("goalalerts",true).apply();
    else sp.edit().putBoolean("clockoverlay",true).apply();tickOnce();
    if(!canOverlay(this)){
     Toast.makeText(this,"Δώστε άδεια «Εμφάνιση πάνω από άλλες εφαρμογές» για τον Ελληνικό TV Launcher και γυρίστε πίσω",Toast.LENGTH_LONG).show();
     try{Intent i=new Intent(android.provider.Settings.ACTION_MANAGE_OVERLAY_PERMISSION,
       Uri.parse("package:"+getPackageName()));startActivity(i);}catch(Exception e){
      try{startActivity(new Intent(android.provider.Settings.ACTION_MANAGE_OVERLAY_PERMISSION));}catch(Exception e2){}}
    }else{
     startGoalService(this,false);
     Toast.makeText(this,w==0?"⚽ Ειδοποιήσεις: ON — αριστερά, πάνω από κάθε εφαρμογή":"🕐 Ρολόι: ON — πάνω μέση, με VPN όταν είναι ενεργό",Toast.LENGTH_LONG).show();
    }
   }else if(w==1){
    sp.edit().putBoolean("goalalerts",false).apply();
    if(!sp.getBoolean("clockoverlay",true)){try{stopService(new Intent(this,GoalOverlayService.class));}catch(Exception e){}}
    else startGoalService(this,false);
    Toast.makeText(this,"⚽ Ειδοποιήσεις: OFF",Toast.LENGTH_SHORT).show();
   }else if(w==3){
    sp.edit().putBoolean("clockoverlay",false).apply();tickOnce();
    if(!sp.getBoolean("goalalerts",false)){try{stopService(new Intent(this,GoalOverlayService.class));}catch(Exception e){}}
    else startGoalService(this,false);
    Toast.makeText(this,"🕐 Ρολόι: OFF",Toast.LENGTH_SHORT).show();
   }else if(w==4){
    if(!canOverlay(this)){
     Toast.makeText(this,"Πρώτα ON και άδεια «Εμφάνιση πάνω από άλλες εφαρμογές»",Toast.LENGTH_LONG).show();
    }else startGoalService(this,true);
   }else{
    showText("Ειδοποιήσεις γκολ / περιόδου / τελικού",
     "Σε γκολ, στο τέλος περιόδου μπάσκετ, στο ημίχρονο και στη λήξη εμφανίζεται μικρό διακριτικό πλαίσιο πάνω αριστερά που αναβοσβήνει στην αρχή — πάνω από κάθε εφαρμογή (π.χ. Netflix, Magenta TV, YouTube) και στην αρχική οθόνη.\n\n"
     +"• Στο γκολ γράφει σκόρερ και λεπτό, όταν τα δίνει η πηγή.\n"
     +"• Αγώνες: ελληνικές ομάδες, η αγαπημένη σας ομάδα και όσοι έχουν τηλεοπτική μετάδοση στο πρόγραμμα δεξιά. Τέλος περιόδου μόνο για ελληνικές/αγαπημένη, για να μην γεμίζει ειδοποιήσεις από όλα τα EuroLeague.\n"
     +"• Φεύγει μόνο του σε 12 δευτερόλεπτα, δεν παίρνει το τηλεχειριστήριο.\n"
     +"• Σέβεται την επιλογή αθλήματος. Έλεγχος κάθε 20 δευτερόλεπτα, άρα μπορεί να αργήσει έως ~20 δευτερόλεπτα.\n"
     +"• Ρολόι: μικρό ψηφιακό ρολόι πάνω μέση σε εφαρμογές και αρχική, με μικρά εικονίδια κατάστασης δίπλα του, πράσινο ενεργό / κόκκινο ανενεργό. Ξεχωριστό ON/OFF από εδώ.\n"
     +"• Κλείνουν όποτε θέλετε από εδώ: OFF. Χρειάζεται μία φορά η άδεια «Εμφάνιση πάνω από άλλες εφαρμογές».");
   }
  });
 }
 public static class GoalOverlayService extends Service{
  Handler h=new Handler(Looper.getMainLooper());
  WindowManager wm; View current=null,clockView=null; boolean showing=false,polling=false,dead=false;
  TextView pillClock=null; StatusIcon[] pillIcons=new StatusIcon[7]; List<String[]> pillVpnCache=null; long pillVpnAt=0;
  ArrayDeque<String[]> queue=new ArrayDeque<>();
  String[] greekTeams={"Παναθηναϊκ","Ολυμπιακ","ΑΕΚ","ΠΑΟΚ","Άρης","Αρης","ΟΦΗ","Ατρόμητ","Αστέρας Τρίπολης","Παναιτωλικ","Βόλος","Λαμία","Λεβαδειακ","Κηφισιά","Πανσερραϊκ","Καλλιθέα","Ηρακλής","ΑΕΛ","Ελλάδα","Ελλάς"};
  public IBinder onBind(Intent i){return null;}
  public void onCreate(){
   super.onCreate();
   wm=(WindowManager)getSystemService(WINDOW_SERVICE);
   NotificationManager nm=(NotificationManager)getSystemService(NOTIFICATION_SERVICE);
   if(nm!=null&&Build.VERSION.SDK_INT>=26){
    NotificationChannel ch=new NotificationChannel("goalalerts","Ειδοποιήσεις γκολ/περιόδου/τελικού",NotificationManager.IMPORTANCE_LOW);
    ch.setDescription("Μικρό πλαίσιο αριστερά σε γκολ, περίοδο και τελικό, ρολόι πάνω μέση");
    nm.createNotificationChannel(ch);
   }
   Intent open=new Intent(this,MainActivity.class);
   open.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK|Intent.FLAG_ACTIVITY_CLEAR_TOP);
   int flags=PendingIntent.FLAG_UPDATE_CURRENT;
   if(Build.VERSION.SDK_INT>=23)flags|=PendingIntent.FLAG_IMMUTABLE;
   PendingIntent pi=PendingIntent.getActivity(this,63,open,flags);
   Notification.Builder b=Build.VERSION.SDK_INT>=26
    ?new Notification.Builder(this,"goalalerts"):new Notification.Builder(this);
   b.setSmallIcon(android.R.drawable.stat_notify_chat)
    .setContentTitle("🔔 Ειδοποιήσεις Launcher: ON")
    .setContentText("Γκολ/περίοδος/τελικό · ρολόι πάνω · ειδοποίηση Muse")
    .setContentIntent(pi).setOngoing(true);
   try{startForeground(63,b.build());}catch(Exception e){}
   h.post(pollRun);h.post(clockRun);h.postDelayed(pingRun,4000);
  }
  boolean alertsOn(){return getSharedPreferences("gr",MODE_PRIVATE).getBoolean("goalalerts",false);}
  boolean clockOn(){return getSharedPreferences("gr",MODE_PRIVATE).getBoolean("clockoverlay",true);}
  Runnable pollRun=new Runnable(){public void run(){
   if(dead)return;
   if(!alertsOn()&&!pillWanted(getSharedPreferences("gr",MODE_PRIVATE))&&!boubouOn(getSharedPreferences("gr",MODE_PRIVATE))&&!showing&&queue.isEmpty()){stopSelf();return;}
   if(alertsOn())poll();
   h.postDelayed(this,20000);
  }};
  Runnable clockRun=new Runnable(){public void run(){
   if(dead)return;
   if(!alertsOn()&&!pillWanted(getSharedPreferences("gr",MODE_PRIVATE))&&!boubouOn(getSharedPreferences("gr",MODE_PRIVATE))&&!showing&&queue.isEmpty()){stopSelf();return;}
   updateClock();
   h.postDelayed(this,1000);
  }};
  // v7.51: «Ειδοποίηση από Μπουμπού» ping poll, ~every minute,
  // only when the user turned it ON and connected his own link.
  boolean pinging=false; String pingShownId=""; long pingShownAt=0;
  Runnable pingRun=new Runnable(){public void run(){
   if(dead)return;
   SharedPreferences pp=getSharedPreferences("gr",MODE_PRIVATE);
   if(boubouOn(pp))boubouPoll();
   // v7.54: while a ping is pending, check every 15s so the
   // 2-minute repeat and a remote clear (answer on the phone)
   // land on time; otherwise about once a minute.
   h.postDelayed(this,boubouPending(pp)?10000:60000);
  }};
  void boubouSound(){
   try{
    SharedPreferences p2=getSharedPreferences("gr",MODE_PRIVATE);
    if(!p2.getBoolean("boubou_sound",false))return; // v7.52: no sound by default
    android.net.Uri u=android.media.RingtoneManager.getDefaultUri(
     android.media.RingtoneManager.TYPE_NOTIFICATION);
    if(u!=null){
     android.media.Ringtone r=android.media.RingtoneManager.getRingtone(this,u);
     if(r!=null){r.play();h.postDelayed(()->{try{r.stop();}catch(Exception e){}},4000);return;}
    }
   }catch(Exception e){}
   try{
    android.media.ToneGenerator tg=new android.media.ToneGenerator(
     android.media.AudioManager.STREAM_NOTIFICATION,80);
    tg.startTone(android.media.ToneGenerator.TONE_PROP_BEEP,450);
    h.postDelayed(()->{try{tg.release();}catch(Exception e){}},1200);
   }catch(Exception e){}
  }
  void boubouPoll(){
   if(pinging)return;pinging=true;
   new Thread(()->{
    try{
     SharedPreferences p2=getSharedPreferences("gr",MODE_PRIVATE);
     String url=p2.getString("boubou_url","");
     if(url.isEmpty()||!p2.getBoolean("boubou_on",false))return;
     String body=fetchS(url+(url.contains("?")?"&":"?")+"t="+System.currentTimeMillis());
     long now=System.currentTimeMillis();
     JSONObject o=null;
     try{o=new JSONObject(body.trim());}catch(Exception e){}
     if(o==null){
      p2.edit().putString("boubou_status","σφάλμα ανάγνωσης").putLong("boubou_status_at",now).apply();
      return;
     }
     String id=o.optString("id","").trim();
     String kind=o.optString("kind","").trim();
     long ts=o.optLong("ts",0)*1000L,exp=o.optLong("expires",0)*1000L;
     p2.edit().putString("boubou_status",id.isEmpty()?"ok, κανένα σημάδι":"ok")
      .putLong("boubou_status_at",now).apply();
     String pendId=p2.getString("boubou_pending_id","");
     boolean pendLocalTest=pendId.startsWith("test-");
     if(id.isEmpty()||id.length()>80){
      // v7.54: ping cleared remotely = answer received on the
      // phone -> stop the repeat cycle at once. A local test
      // pending is kept and repeats on the same 2min cycle.
      if(!pendId.isEmpty()&&!pendLocalTest){
       p2.edit().remove("boubou_pending_id").remove("boubou_pending_kind")
        .putLong("boubou_cycle_at",0).apply();
       return;
      }
      if(pendLocalTest&&boubouPending(p2)){
       long cyc=p2.getLong("boubou_cycle_at",0);
       if(cyc>0&&now-cyc<boubouRepeatMs(p2))return;
       p2.edit().putLong("boubou_cycle_at",now)
        .putLong("boubou_last_shown",now).apply();
       boubouSound();
       h.post(()->{
        for(String[] q:queue)if(q.length>2&&q[2].equals("2"))return;
        queue.add(new String[]{"🔔 Η "+boubouName(p2)+" σε θέλει",
         boubouKindLabel("test")+" · δείτε το κινητό","2"});showNext();
       });
      }
      return;
     }
     if(!kind.equals("approval")&&!kind.equals("urgent")
       &&!kind.equals("strange")&&!kind.equals("test"))return;
     if((exp>0&&exp<now)
       ||(ts>0&&(now-ts>6L*60L*60L*1000L||ts-now>10L*60L*1000L))){
      if(id.equals(pendId))p2.edit().remove("boubou_pending_id")
       .remove("boubou_pending_kind").putLong("boubou_cycle_at",0).apply();
      return; // expired/stale ping
     }
     if(id.equals(p2.getString("boubou_seen_id",""))){
      if(id.equals(pendId))p2.edit().remove("boubou_pending_id")
       .remove("boubou_pending_kind").putLong("boubou_cycle_at",0).apply();
      return; // marked seen
     }
     boolean same=id.equals(pendId);
     // v7.54 repeat cycle: all off at +1min from show start,
     // next show at +2min while the ping is still pending.
     long cyc=p2.getLong("boubou_cycle_at",0);
     if(same&&cyc>0&&now-cyc<boubouRepeatMs(p2))return;
     SharedPreferences.Editor e=p2.edit()
      .putString("boubou_pending_id",id).putString("boubou_pending_kind",kind)
      .putLong("boubou_pending_exp",exp>0?exp:now+6L*60L*60L*1000L)
      .putLong("boubou_snooze_until",0)
      .putLong("boubou_cycle_at",now)
      .putLong("boubou_last_shown",now);
     e.apply();
     pingShownId=id;pingShownAt=now;
     // v7.55: small centre frame just below the top time bar
     // everywhere (home + other apps), gentle pulse, no sound
     // by default, no remote steal; bell by clock pulses.
     boubouSound();
     final String body2=boubouKindLabel(kind)+" · δείτε το κινητό";
     h.post(()->{
      for(String[] q:queue)if(q.length>2&&q[2].equals("2"))return;
      queue.add(new String[]{"🔔 Η "+boubouName(p2)+" σε θέλει",body2,"2"});showNext();
     });
    }catch(Exception e){}finally{pinging=false;}
   }).start();
  }
  public int onStartCommand(Intent i,int f,int id){
   if(i!=null&&i.getStringExtra("centerTitle")!=null){
    final String ct=i.getStringExtra("centerTitle");
    final String cb=i.getStringExtra("centerBody");
    h.post(()->{queue.add(new String[]{ct,cb==null?"":cb,"1"});showNext();});
   }else if(i!=null&&i.getBooleanExtra("test",false)){
    enqueue("⚽ ΓΚΟΛ! Παλέρμο 62′","Γκαμπριελόνι, Αλεσάντρο\nΜπολόνια 1–1 Παλέρμο\nΔοκιμή — έτσι θα φαίνεται");
   }else if(i!=null&&i.getBooleanExtra("boubouShow",false)){
    SharedPreferences p2=getSharedPreferences("gr",MODE_PRIVATE);
    if(boubouPending(p2)){
     final String body2=boubouKindLabel(p2.getString("boubou_pending_kind",""))
      +" · δείτε το κινητό";
     h.post(()->{
      for(String[] q:queue)if(q.length>2&&q[2].equals("2"))return;
      queue.add(new String[]{"🔔 Η "+boubouName(p2)+" σε θέλει",body2,"2"});showNext();
     });
    }
   }else if(i!=null&&i.getBooleanExtra("boubouNow",false)){
    if(boubouOn(getSharedPreferences("gr",MODE_PRIVATE)))boubouPoll();
   }else if(!alertsOn()&&!pillWanted(getSharedPreferences("gr",MODE_PRIVATE))
     &&!boubouOn(getSharedPreferences("gr",MODE_PRIVATE))){
    stopSelf();return START_NOT_STICKY;
   }
   updateClock();
   return START_STICKY;
  }
  public void onDestroy(){
   dead=true;h.removeCallbacks(pollRun);h.removeCallbacks(clockRun);h.removeCallbacks(pingRun);removeCurrent();removeClock();
   super.onDestroy();
  }
  int dp(int v){return (int)(v*getResources().getDisplayMetrics().density+0.5f);}
  WindowManager.LayoutParams overlayLp(int gravity,int x,int y){
   WindowManager.LayoutParams lp=new WindowManager.LayoutParams(
    WindowManager.LayoutParams.WRAP_CONTENT,WindowManager.LayoutParams.WRAP_CONTENT,
    Build.VERSION.SDK_INT>=26?WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY
      :WindowManager.LayoutParams.TYPE_PHONE,
    WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE
      |WindowManager.LayoutParams.FLAG_NOT_TOUCHABLE
      |WindowManager.LayoutParams.FLAG_LAYOUT_IN_SCREEN,
    PixelFormat.TRANSLUCENT);
   lp.gravity=gravity;lp.x=x;lp.y=y;return lp;
  }
  boolean vpnActive(){return vpnActiveCtx(this);}
  void removeClock(){
   if(clockView!=null){try{wm.removeView(clockView);}catch(Exception e){}clockView=null;pillClock=null;}
  }
  void updateClock(){
   if(dead)return;
   // v7.46: while the home screen is in front it draws the pill
   // itself; the overlay must NOT draw a second clock over it.
   // Over other apps the overlay shows the SAME pill component.
   SharedPreferences p2=getSharedPreferences("gr",MODE_PRIVATE);
   if(homeForeground||!pillWanted(p2)||!canOverlay(this)){removeClock();return;}
   long now=System.currentTimeMillis();
   if(pillVpnCache==null||now-pillVpnAt>=60000){pillVpnCache=vpnAppsCtx(this);pillVpnAt=now;}
   if(clockView==null){
    TextView[] co=new TextView[1];
    LinearLayout pill=makeStatusPill(this,co,pillIcons);pillClock=co[0];
    boolean vis=refreshStatusPill(this,p2,pillClock,pillIcons,pill,pillVpnCache,true);
    if(!vis)return;
    try{wm.addView(pill,overlayLp(Gravity.TOP|Gravity.CENTER_HORIZONTAL,0,dp(6)));}
    catch(Exception e){clockView=null;return;}
    clockView=pill;
   }else{
    boolean vis=refreshStatusPill(this,p2,pillClock,pillIcons,
      (LinearLayout)clockView,pillVpnCache,true);
    if(!vis)removeClock();
   }
  }
  void enqueue(final String title,final String body){
   h.post(()->{queue.add(new String[]{title,body,"0"});showNext();});
  }
  void removeCurrent(){
   if(current!=null){try{wm.removeView(current);}catch(Exception e){}current=null;}
   showing=false;
  }
  void showNext(){
   if(dead||showing||queue.isEmpty())return;
   if(!canOverlay(this)){stopSelf();return;}
   String[] m=queue.poll();
   TextView t=new TextView(this);
   t.setText(m[0]+"\n"+m[1]);
   t.setTextSize(17);t.setTextColor(Color.rgb(226,234,244));
   t.setTypeface(Typeface.DEFAULT_BOLD);
   t.setPadding(dp(18),dp(14),dp(18),dp(14));
   boolean center=m.length>2&&m[2].equals("1");
   boolean boubou=m.length>2&&m[2].equals("2");
   if(center)t.setGravity(Gravity.CENTER);
   if(boubou){t.setTextSize(17);t.setGravity(Gravity.CENTER);
    t.setPadding(dp(22),dp(14),dp(22),dp(14));t.setLineSpacing(3f,1.18f);
    t.setTextColor(Color.rgb(230,243,236));
    t.setShadowLayer(dp(6),0,dp(2),Color.argb(160,16,90,60));}
   t.setMaxWidth(dp(center?540:boubou?400:440));
   GradientDrawable g;
   if(boubou){
    g=new GradientDrawable(GradientDrawable.Orientation.TL_BR,
     new int[]{Color.argb(235,16,42,36),Color.argb(235,10,22,26)});
    g.setCornerRadius(dp(20));
    g.setStroke(dp(2),Color.argb(215,82,220,170));
   }else{
    g=new GradientDrawable();
    g.setColor(Color.argb(228,13,17,23));g.setCornerRadius(dp(18));
    g.setStroke(dp(2),Color.argb(220,52,211,153));
   }
   t.setBackground(g);t.setElevation(dp(boubou?12:8));
   try{wm.addView(t,center?overlayLp(Gravity.CENTER,0,0)
     :boubou?overlayLp(Gravity.TOP|Gravity.CENTER_HORIZONTAL,0,dp(40))
     :overlayLp(Gravity.TOP|Gravity.START,dp(28),dp(42)));}
   catch(Exception e){stopSelf();return;}
   current=t;showing=true;
   final View v=t;final long t0=System.currentTimeMillis();
   if(boubou){
    // v7.52: gentle soft pulse the whole ~14s (noticed
    // without sound, never harsh), then it leaves by itself;
    // the 🔔 by the clock keeps pulsing while pending.
    Runnable pulse=new Runnable(){public void run(){
     if(current!=v)return;
     long el=System.currentTimeMillis()-t0;
     double ph=Math.sin(el*Math.PI/950.0);
     v.setAlpha((float)(0.84+0.16*ph));
     h.postDelayed(this,80);
    }};
    h.post(pulse);
    h.postDelayed(()->{removeCurrent();showNext();},14000);
   }else{
    // blink for the first ~4 seconds, then steady
    Runnable blink=new Runnable(){public void run(){
     if(current!=v)return;
     long el=System.currentTimeMillis()-t0;
     if(el>4200){v.setAlpha(1f);return;}
     v.setAlpha(((el/450)%2==0)?1f:0.30f);
     h.postDelayed(this,450);
    }};
    h.post(blink);
    h.postDelayed(()->{removeCurrent();showNext();},12000);
   }
  }
  String fetchS(String u){
   try{HttpURLConnection c=(HttpURLConnection)new URL(u).openConnection();
    c.setConnectTimeout(8000);c.setReadTimeout(8000);
    c.setRequestProperty("User-Agent",GN_UA);
    c.setRequestProperty("Accept-Language","el-GR,el;q=0.9");
    BufferedReader br=new BufferedReader(new InputStreamReader(c.getInputStream(),"UTF-8"));
    StringBuilder sb=new StringBuilder();String l;
    while((l=br.readLine())!=null&&sb.length()<3000000)sb.append(l).append('\n');
    return sb.toString();
   }catch(Exception e){return "";}
  }
  String nameOf(JSONObject m,String k){
   JSONObject o=m.optJSONObject(k);
   return o!=null?o.optString("name",""):m.optString(k,"");
  }
  String norm(String x){
   String t=x.toLowerCase(new Locale("el"));
   t=t.replace("ά","α").replace("έ","ε").replace("ή","η").replace("ί","ι")
      .replace("ό","ο").replace("ύ","υ").replace("ώ","ω").replace("ϊ","ι").replace("ϋ","υ");
   t=t.replace("ς","σ");
   return t.replaceAll("[^\\p{L}\\p{N} ]"," ").replaceAll("\\s+"," ").trim();
  }
  boolean teamIn(String titleNorm,String team){
   String b=norm(team);
   if(b.length()<3)return false;
   if(titleNorm.contains(b))return true;
   String[] tw=titleNorm.split(" ");
   for(String w:b.split(" ")){
    if(w.length()<=2)continue;
    for(String y:tw){
     if(y.equals(w))return true;
     int n=Math.min(5,Math.min(w.length(),y.length()));
     if(n>=4&&w.substring(0,n).equals(y.substring(0,n)))return true;
    }
   }
   return false;
  }
  // titles from the TV broadcasts programme (right panel source);
  // refreshed from the programme page at most every 10 minutes
  String[] broadcastTitles(SharedPreferences sp){
   // v7.60: titles are saved by broadcastsText() (direct source);
   // no separate fetch here.
   String all=sp.getString("bctitles","");
   return all.isEmpty()?new String[0]:all.split("\n");
  }
  boolean greekOrFav(String home,String away,String fav){
   String all=home+" "+away;
   if(!fav.equals("Όλες")&&all.contains(fav.substring(0,Math.min(5,fav.length()))))return true;
   for(String g:greekTeams)if(all.contains(g))return true;
   return false;
  }
  boolean inBroadcasts(String home,String away,String[] titles){
   for(String title:titles){
    String tn=norm(title);
    if(teamIn(tn,home)&&teamIn(tn,away))return true;
   }
   return false;
  }
  int quarterOf(String st){
   String x=st==null?"":st.toLowerCase(new Locale("el"));
   if(x.contains("1st_quarter")||x.contains("1st_period"))return 1;
   if(x.contains("2nd_quarter")||x.contains("2nd_period"))return 2;
   if(x.contains("3rd_quarter")||x.contains("3rd_period"))return 3;
   if(x.contains("4th_quarter")||x.contains("4th_period"))return 4;
   if(x.contains("overtime"))return 5;
   return 0;
  }
  // scorer name + minute from Athletiko event incidents, e.g.
  // action "Γκολ", content "<span>1 - 1</span> Γκαμπριελόνι,
  // Αλεσάντρο<br>Γκόμες, Κλαούντιο" (scorer, then assist)
  String[] scorerOf(JSONObject m,String team,int hs,int as){
   try{
    JSONObject ev=m.optJSONObject("event");
    String eid=ev!=null?ev.optString("id",""):"";
    if(eid.isEmpty())return null;
    String j=fetchS("https://widgetapi.athletiko.gr/widget/events/"+eid);
    JSONObject root=new JSONObject(j);
    JSONArray inc=root.optJSONArray("incidents");
    if(inc==null)return null;
    for(int i=0;i<inc.length();i++){
     JSONObject it=inc.optJSONObject(i);if(it==null)continue;
     JSONObject act=it.optJSONObject("action");
     String an=act!=null?act.optString("name",""):it.optString("action_raw","");
     if(!an.equals("Γκολ"))continue;
     String content=it.optString("content","");
     String plain=content.replaceAll("<br\\s*/?>","\n").replaceAll("<[^>]+>","").trim();
     String[] parts=plain.split("\n");
     String first=parts.length>0?parts[0].trim():"";
     // drop leading score "1 - 1"
     first=first.replaceFirst("^\\d+\\s*-\\s*\\d+\\s*","").trim();
     if(first.isEmpty())continue;
     String minute="";
     try{
      JSONObject raw=it.optJSONObject("raw_incident");
      JSONObject pl=raw!=null?raw.optJSONObject("payload"):null;
      JSONObject evv=pl!=null?pl.optJSONObject("event"):null;
      int mt=evv!=null?evv.optInt("match_time",0):0;
      if(mt>0)minute=(mt>90?"90+"+(mt-90):String.valueOf(mt))+"′";
     }catch(Exception e){}
     if(minute.isEmpty()){
      java.util.regex.Matcher mm=java.util.regex.Pattern.compile("^(\\d{1,3}):([0-5]\\d)$")
        .matcher(it.optString("time","").trim());
      if(mm.matches()){int mn=Integer.parseInt(mm.group(1))+1;
       minute=(mn>90?"90+"+(mn-90):String.valueOf(mn))+"′";}
     }
     return new String[]{first,minute};
    }
   }catch(Exception e){}
   return null;
  }
  void poll(){
   if(polling)return;polling=true;
   new Thread(()->{
    try{
     SharedPreferences sp=getSharedPreferences("gr",MODE_PRIVATE);
     String fav=sp.getString("team","Όλες"),sportPref=sp.getString("sport","Όλα");
     String[] bcTitles=broadcastTitles(sp);
     JSONArray all=new JSONArray();
     SimpleDateFormat df=new SimpleDateFormat("yyyy-MM-dd");
     df.setTimeZone(TimeZone.getTimeZone("Europe/Athens"));
     Calendar c=Calendar.getInstance(TimeZone.getTimeZone("Europe/Athens"));
     for(int d=0;d<2;d++){
      String j=fetchS("https://widgetapi.athletiko.gr/widget/matches/daily/"+df.format(c.getTime()));
      try{JSONArray a=new JSONArray(j);for(int i=0;i<a.length();i++)all.put(a.get(i));}catch(Exception e){}
      c.add(Calendar.DAY_OF_YEAR,-1);
     }
     if(all.length()==0)return;
     JSONObject state;
     try{state=new JSONObject(sp.getString("goalstate","{}"));}catch(Exception e){state=new JSONObject();}
     boolean baseline=state.length()==0;
     JSONObject next=new JSONObject();
     for(int i=0;i<all.length();i++){
      JSONObject m=all.optJSONObject(i);if(m==null)continue;
      String home=nameOf(m,"home_team"),away=nameOf(m,"away_team");
      String sport=nameOf(m,"sport");
      if(home.isEmpty()||away.isEmpty())continue;
      if(!sportPref.equals("Όλα")&&!sport.contains(sportPref))continue;
      boolean gf=greekOrFav(home,away,fav);
      boolean bc=!gf&&inBroadcasts(home,away,bcTitles);
      if(!gf&&!bc)continue;
      if(m.isNull("home_score")||m.isNull("away_score"))continue;
      int hs=m.optInt("home_score"),as=m.optInt("away_score");
      String st=m.optString("match_status",m.optString("status",""));
      String low=st.toLowerCase(new Locale("el"));
      boolean live=low.contains("live")||low.contains("progress")||low.contains("half")
        ||low.contains("period")||low.contains("quarter")||low.contains("overtime")||low.contains("break")
        ||m.optString("status","").equalsIgnoreCase("live");
      boolean ended=low.contains("ended")||low.contains("closed")||low.contains("finished")
        ||st.equalsIgnoreCase("aet");
      String cat=live?"live":ended?"ended":"other";
      String id=m.optString("id","");
      String key=(id.isEmpty()?home+"|"+away+"|"+m.optString("start_time",""):id);
      next.put(key,hs+"-"+as+"-"+cat+"-"+st);
      if(baseline)continue;
      String prev=state.optString(key,"");
      if(prev.isEmpty())continue;
      String[] pf=prev.split("-",4);
      if(pf.length<3)continue;
      int phs=0,pas=0;
      try{phs=Integer.parseInt(pf[0]);pas=Integer.parseInt(pf[1]);}catch(Exception e){continue;}
      String pcat=pf[2];
      String pst=pf.length>3?pf[3]:"";
      String comp=nameOf(m,"competition");
      String compLine=comp.isEmpty()?"":"\n"+comp;
      if(sport.contains("Ποδόσφαιρο")&&live&&(hs+as)>(phs+pas)){
       String team=hs>phs?home:away;
       String[] sc=scorerOf(m,team,hs,as);
       String minute=sc!=null&&!sc[1].isEmpty()?" "+sc[1]:"";
       if(minute.isEmpty()){
        String tm=m.optString("time","").trim();
        java.util.regex.Matcher mm=java.util.regex.Pattern.compile("^(\\d{1,3}):([0-5]\\d)$").matcher(tm);
        if(mm.matches()){int mn=Integer.parseInt(mm.group(1))+1;minute=" "+(mn>90?"90+"+(mn-90):String.valueOf(mn))+"′";}
       }
       String scorerLine=sc!=null&&!sc[0].isEmpty()?sc[0]+"\n":"";
       enqueue("⚽ ΓΚΟΛ! "+team+minute,scorerLine+home+" "+hs+"–"+as+" "+away+compLine);
      }else if(sport.contains("Μπάσκετ")&&gf&&live){
       int pq=quarterOf(pst),q=quarterOf(st);
       boolean half=low.contains("halftime")||low.contains("half_time");
       boolean phalf=pst.toLowerCase(new Locale("el")).contains("halftime");
       if(half&&!phalf){
        enqueue("🏀 Ημίχρονο",home+" "+hs+"–"+as+" "+away+compLine);
       }else if(pq>0&&q>pq&&pq<4){
        String[] ord={"","1ης","2ης","3ης"};
        enqueue("🏀 Τέλος "+ord[pq]+" περιόδου",home+" "+hs+"–"+as+" "+away+compLine);
       }
      }else if(sport.contains("Ποδόσφαιρο")&&live
          &&(low.contains("halftime")||low.contains("half_time"))
          &&!pst.toLowerCase(new Locale("el")).contains("halftime")){
       enqueue("⚽ Ημίχρονο",home+" "+hs+"–"+as+" "+away+compLine);
      }
      if(pcat.equals("live")&&ended){
       enqueue("🏁 Τελικό",home+" "+hs+"–"+as+" "+away+compLine);
      }
     }
     sp.edit().putString("goalstate",next.toString()).apply();
    }catch(Exception e){}finally{polling=false;}
   }).start();
  }
 }

 public void onBackPressed(){}
}
'''
open(os.path.join(srcdir,'MainActivity.java'),'w').write(java)
classes=os.path.join(work,'classes');os.makedirs(classes)
run([os.path.join(JAVA,'javac'),'-source','8','-target','8','-classpath',AJAR,'-d',classes,os.path.join(srcdir,'MainActivity.java')])
dex=os.path.join(work,'dex');os.makedirs(dex);cfs=[]
for dp,_,fs in os.walk(classes):
 for f in fs:cfs.append(os.path.join(dp,f))
run([os.path.join(BT,'d8'),'--lib',AJAR,'--min-api','21','--output',dex]+cfs)
compiled=os.path.join(work,'compiled.zip');run([os.path.join(BT,'aapt2'),'compile','--dir',res,'-o',compiled])
unsigned=os.path.join(work,'unsigned.apk');run([os.path.join(BT,'aapt2'),'link','-o',unsigned,'-I',AJAR,'--manifest',os.path.join(work,'AndroidManifest.xml'),compiled,'--min-sdk-version','21','--target-sdk-version','28','--version-code','127','--version-name','7.75'])
with zipfile.ZipFile(unsigned,'a',zipfile.ZIP_DEFLATED) as z:
 z.write(os.path.join(dex,'classes.dex'),'classes.dex')
 # v7.13: hls.js for Spaces WebView playback (same file as the
 # standalone X Greek Spaces app, Apache-2.0)
 _hls_cands=[os.path.join(os.path.dirname(os.path.abspath(__file__)),'assets','hls.min.js'),
  os.path.expanduser('~/workspace/x-greek-spaces/app/hls.min.js')]
 _hls=next((c for c in _hls_cands if os.path.exists(c)),None)
 assert _hls,'hls.min.js not found'
 z.write(_hls,'assets/hls.min.js')
aligned=os.path.join(work,'aligned.apk');run([os.path.join(BT,'zipalign'),'-f','4',unsigned,aligned])
final=os.path.join(OUT,'greek-tv-launcher.apk');ks=os.path.join(ROOT,'release.keystore')
run([os.path.join(BT,'apksigner'),'sign','--ks',ks,'--ks-pass','pass:android','--key-pass','pass:android','--v1-signing-enabled','true','--v2-signing-enabled','true','--v3-signing-enabled','true','--out',final,aligned])
run([os.path.join(BT,'apksigner'),'verify','--verbose',final])
print(final,os.path.getsize(final))
