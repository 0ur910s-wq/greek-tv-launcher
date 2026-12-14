# Ελληνικός TV Launcher

Ελληνικός launcher για Android TV / Google TV, για οποιονδήποτε στην Ελλάδα.

## Χαρακτηριστικά
- Ελληνικό μενού και ημερομηνία, ρολόι και καιρός περιοχής
- Ειδήσεις και αθλητικές ειδήσεις με ενσωματωμένο browser για τα άρθρα
- Live σκορ ελληνικών ομάδων, επιλογή αγαπημένης ομάδας και αθλήματος ή όλα
- Επόμενες αθλητικές μεταδόσεις με ώρα/κανάλι και υπενθύμιση αγώνα
- Μπάρα εφαρμογών με πραγματικά εικονίδια, Move/Remove/Add
- Widgets με Move/Remove/Add
- Ταινίες/σειρές από ελληνικές και διεθνείς υπηρεσίες (όπου είναι εγκατεστημένες)
- Υπενθυμίσεις, ταπετσαρίες
- Προαιρετική σύνδεση Simkl: το client_id μπαίνει από το κινητό με QR (τοπική φόρμα στο ίδιο Wi-Fi, χωρίς πληκτρολόγηση στην TV), μετά σύνδεση με QR/PIN
- Προαιρετική σύνδεση Google για ημερολόγιο/Gmail από τον λογαριασμό της TV
- Σκοτεινό θέμα με επιλογή, φόντα
- Ελαφρύ, για Xiaomi Box/TV και Cosmote/Nova boxes όπου επιτρέπεται εγκατάσταση

## Κώδικας
- `src/gr/ellinikos/launcher/MainActivity.java` — κύρια εφαρμογή (Java, χωρίς εξωτερικές βιβλιοθήκες)
- `AndroidManifest.xml`
- `build_greek_launcher.py` — script χτισίματος APK (απαιτεί Android SDK build-tools και δικό σας keystore)

## Άδεια
Apache License 2.0 — δείτε `LICENSE` και `NOTICE`.
Εμπνευσμένο από το [techgenius1/tvOS-Launcher](https://github.com/techgenius1/tvOS-Launcher) (Apache-2.0).
