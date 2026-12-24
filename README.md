# Κερνάω εγώ! / It's On Me!

<img src="art/app-icon.png" width="150" alt="A hand holding a taverna bill over a checked tablecloth">

[Ελληνικά](#ελληνικά) · [English](#english)

<p><img src="hub/screens/2.jpg" width="24%" alt="Standing still: the plates hang in the air">
<img src="hub/screens/4.jpg" width="24%" alt="The captain and his anchor on the beach">
<img src="hub/screens/6.jpg" width="24%" alt="The wedding">
<img src="hub/screens/7.jpg" width="24%" alt="The bouzouki club"></p>

## Ελληνικά

Καβγάς σε ελληνική ταβέρνα για το ποιος θα πληρώσει τον λογαριασμό. Ο χρόνος κυλάει μόνο όταν κουνιέσαι: στάσου και σκέψου, κουνήσου και πετάνε όλα.

- **Πιάνεις τα πιάτα στον αέρα** και τα στέλνεις πίσω, αναποδογυρίζεις τραπέζια, πετάς χταπόδια, καρπούζια και τζατζίκι
- **5 μαγαζιά με το δικό τους αφεντικό**: ταβέρνα, παραλία, πλατεία χωριού, γάμος, μπουζούκια
- **24 πελάτες** που επιμένουν να πληρώσουν, και τρεις με κόλπα: ο φωτογράφος, η θεία, ο λογιστής
- **7 ήρωες**, ανάμεσά τους η γιαγιά με την παντόφλα που γυρίζει
- **90 αστέρια, 24 βραβεία**, ρούχα, κάρτες και δύσκολη βραδιά
- **Όλες οι ατάκες με φωνή**
- Στολίζεται τα Χριστούγεννα, την Τσικνοπέμπτη, το Πάσχα και τον Δεκαπενταύγουστο

**Εγκατάσταση:** κατέβασε το `ItsOnMe.apk` από τις [εκδόσεις](../../releases/latest). Θέλει Android 8 ή νεότερο. Μετά ενημερώνεται μόνο του. Παίζεται χωρίς ίντερνετ, χωρίς διαφημίσεις.

## English

A brawl in a Greek taverna over who gets to pay the bill. Time only moves when you do: stand still and think, move and everything flies.

- **Catch plates in mid-air** and send them back, flip tables, throw octopuses, watermelons and tzatziki
- **5 places, each with its own boss**: taverna, beach, village square, wedding, bouzouki club
- **24 customers** who insist on paying, and three with tricks: the photographer, the aunt, the accountant
- **7 heroes**, among them the grandma whose slipper always comes back
- **90 stars, 24 awards**, clothes, cards and a hard mode
- **Every line is spoken**, in Greek
- Decorated for Christmas, Tsiknopempti, Easter and August 15th

The game is in Greek only.

**Install:** get `ItsOnMe.apk` from [Releases](../../releases/latest). It needs Android 8 or newer. After that it updates itself. Works offline, no ads.

## How it is made
- `web/` is the whole game: one HTML page, no libraries. The people are drawn live in 3D (WebGL2), the rooms and the food are pictures rendered in Blender
- `app/` is a small Android app in Java that shows it, with the self update
- `art/` has the scripts that make the models, the pictures, the icon and the voice clips. Hand model: WebXR Input Profiles, MIT (`art/hand-LICENSE.md`)
- `version.txt` holds the version name and code, `changelog.json` what is new. A push to `main` builds the APK, and a new version gets a release and `hub/feed.json`
- Font: Fira Sans Extra Condensed, SIL Open Font License (`web/fonts/OFL.txt`)

Repository secrets: `ANDROID_KEYSTORE_BASE64` and `ANDROID_KEYSTORE_PASS` (key alias `itsonme`).
