# वाल्मीकिरामायणस्तोत्रसुधा

The stotras, prayers and blessings of the Vālmīki Rāmāyaṇa, and the sargas that are read for a particular end. `valmiki-ramayana-stotra-sudha.tex` is the book:

1. रामायणसङ्ग्रहाः: the places where the story is told in short, and the Gāyatrī-Rāmāyaṇam (`sangraha/`)
2. the stotras in the order of the kāṇḍas (`kanda-1/` to `kanda-7/`)
3. पारायणघट्टाः: the sargas read for an end, whole, in the order of the text (`parayana/`), with a table of the ends and pages at the head
4. परिशिष्टम्: the chapter of the Umāsaṃhitā that names those ends (`parishishta/`)

## Text

The text is that of the Gita Press edition, copied unchanged from ValmikiRamayanam-GitaPress, and the sarga and verse numbers are its own. Each verse carries its number as a comment (`%6-18-33`; `ab` or `cd` where a passage begins or ends in mid-verse). In the short passages the speaker's name (`\uvacha`) and the closing line are added; whole sargas keep the closing line of the edition. **Correct a misreading there, not here:** once a day `sync_verses.py` of [itihaasa-styles](https://github.com/stotrasamhita/itihaasa-styles) copies the verses that have changed there and pushes them to this repository. Titles and footnotes stay as they are. `source-exceptions.tsv` lists the verses that differ on purpose, each with its reason; `source-commit.txt` is the state of the source the verses were last copied from. To run it by hand, with the repositories side by side: `python3 ../itihaasa-styles/sync_verses.py` shows the differences, `--write` copies the verses.

A sarga that is both a stotra and a pārāyaṇa passage in its own right is printed once, in the kāṇḍa where it belongs, and the table gives its page: 1.36–44, 2.25, 6.128.

The Umāsaṃhitā chapter is from श्रीरामभक्तिकल्पलता (V. K. Subrahmaṇya Śāstrī, Kumbhakonam, 1931), pp. 27–32. Its footnotes follow a southern numbering of the sargas; in the Yuddhakāṇḍa their 116, 117 and 131 are 113, 114 and 128 here. Which Umāsaṃhitā it is has not been traced. `% ?` in the file marks readings still to be checked. The kaccit-sarga (2.100) is not in that chapter.

## Building

```bash
latexmk -xelatex valmiki-ramayana-stotra-sudha.tex
```

It needs XeLaTeX and the fonts Sanskrit 2003, Noto Sans and Candara. `shloka.sty`, `autocols.sty`, `devata.sty`, `preamble.tex` and `devata-images/` are copies from [stotra-sangrahah](https://github.com/stotrasamhita/stotra-sangrahah); `preamble.tex` has a few macros added at the end.

## Stotras shared with स्तोत्रमहोदधिः

[स्तोत्रमहोदधिः](https://github.com/stotrasamhita/stotra-sangrahah) has only a selection. `shared.tsv` lists the stotras kept in both places as the same text, and `python3 check_shared.py`, with the two repositories side by side, shows any that differ. **Correct a shared stotra in both.**

Five more are there only as extracts, so they are not in `shared.tsv`: देवकृत-विष्णुस्तुतिः (1.15.33–34), जटायुमोक्षः (3.68.29–30), ताराकृत-रामस्तुतिः (4.24.31–32), जाम्बवत्कृत-हनुमत्प्रशंसा (4.66.2–7, 35–37) and देवकृत-शिवस्तुतिः (7.6.1–2, 8).

सङ्क्षेपरामायणम्, आदित्यहृदयम् and ब्रह्मकृत-रामस्तवः are in both, but not as copies: there they follow the recited text, here the Gita Press edition.

## Contents

| Part | Title | Sarga and verses | File |
|---|---|---|---|
| रामायणसङ्ग्रहाः | सङ्क्षेपरामायणम् | 1.1 | `sangraha/SankshepaRamayanam.tex` |
| रामायणसङ्ग्रहाः | काव्यसङ्क्षेपः | 1.3 | `sangraha/KavyaSankshepa.tex` |
| रामायणसङ्ग्रहाः | रामवृत्तसंश्रवः | 5.31 | `sangraha/RamavrttaSamshrava.tex` |
| रामायणसङ्ग्रहाः | हनुमदुपदेशः | 5.51 | `sangraha/HanumadUpadesha.tex` |
| रामायणसङ्ग्रहाः | हनूमद्भरतसम्भाषणम् | 6.126 | `sangraha/HanumadBharataSambhashanam.tex` |
| रामायणसङ्ग्रहाः | गायत्रीरामायणम् | 24 verses | `sangraha/GayatriRamayanam.tex` |
| बालकाण्डः | देवकृत-विष्णुप्रार्थना | 1.15.19–26ab | `kanda-1/DevakrtaVishnuprarthana.tex` |
| बालकाण्डः | कश्यपकृत-विष्णुस्तुतिः | 1.29.12–18 | `kanda-1/KashyapakrtaVishnuStuti.tex` |
| बालकाण्डः | स्कन्दोत्पत्तिः | 1.36–37 | `kanda-1/Skandotpatti.tex` |
| बालकाण्डः | गङ्गावतरणम् | 1.38–44 | `kanda-1/Gangavataranam.tex` |
| बालकाण्डः | सीताकन्यादानम् | 1.73.26–28ab | `kanda-1/SitaKanyadanam.tex` |
| बालकाण्डः | परशुरामकृत-रामस्तुतिः | 1.76.13–20 | `kanda-1/ParashuramakrtaRamaStuti.tex` |
| अयोध्याकाण्डः | रामगुणवर्णनम् | 2.1.6–35; 2.2.26–54 | `kanda-2/RamaGunaVarnanam.tex` |
| अयोध्याकाण्डः | कौसल्याकृत-स्वस्त्ययनम् | 2.25 | `kanda-2/KausalyakrtaSvastyayanam.tex` |
| अयोध्याकाण्डः | सुमित्राकृत-लक्ष्मणोपदेशः | 2.40.5–9 | `kanda-2/SumitraUpadesha.tex` |
| अयोध्याकाण्डः | सीताकृत-गङ्गाप्रार्थना | 2.52.83–91 | `kanda-2/SitakrtaGangaPrarthana.tex` |
| अयोध्याकाण्डः | सीताकृत-यमुना-न्यग्रोध-प्रार्थना | 2.55.19–25 | `kanda-2/SitakrtaYamunaNyagrodhaPrarthana.tex` |
| अयोध्याकाण्डः | कच्चित्सर्गः | 2.100 | `kanda-2/KacchitSarga.tex` |
| अरण्यकाण्डः | मुनिकृत-रामप्रार्थना | 3.1.18cd–21 | `kanda-3/MunikrtaRamaPrarthana.tex` |
| अरण्यकाण्डः | जटायुमोक्षः | 3.68.29–31 | `kanda-3/JatayuMoksha.tex` |
| किष्किन्धाकाण्डः | रामकृत-हनुमत्प्रशंसा | 4.3.26–35 | `kanda-4/RamakrtaHanumatPrashamsa.tex` |
| किष्किन्धाकाण्डः | ताराकृत-रामस्तुतिः | 4.24.31–40 | `kanda-4/TarakrtaRamaStuti.tex` |
| किष्किन्धाकाण्डः | जाम्बवत्कृत-हनुमत्प्रशंसा | 4.66 | `kanda-4/JambavatkrtaHanumatprashamsa.tex` |
| सुन्दरकाण्डः | हनुमत्कृत-देवनमस्कारः | 5.13.59–67 | `kanda-5/HanumatkrtaDevaNamaskara.tex` |
| सुन्दरकाण्डः | रामलक्षणवर्णनम् | 5.35.8–23 | `kanda-5/RamaLakshanaVarnanam.tex` |
| सुन्दरकाण्डः | जयघोषः | 5.42.33–36 | `kanda-5/JayaGhosha.tex` |
| सुन्दरकाण्डः | सीताकृत-अग्निप्रार्थना | 5.53.27–30 | `kanda-5/SitakrtaAgniPrarthana.tex` |
| युद्धकाण्डः | शरणागतिः | 6.18.24–34 | `kanda-6/Sharanagati.tex` |
| युद्धकाण्डः | आदित्यहृदयम् | 6.105 | `kanda-6/AdityaHrdayam.tex` |
| युद्धकाण्डः | मन्दोदरीकृत-रामस्तुतिः | 6.111.11cd–14 | `kanda-6/MandodarikrtaRamaStuti.tex` |
| युद्धकाण्डः | ब्रह्मकृत-रामस्तवः | 6.117.13–32 | `kanda-6/BrahmakrtaRamaStava.tex` |
| युद्धकाण्डः | श्रीरामपट्टाभिषेकः | 6.128 | `kanda-6/RamaPattabhisheka.tex` |
| उत्तरकाण्डः | देवकृत-शिवस्तुतिः | 7.6.2–8 | `kanda-7/DevakrtaShivaStuti.tex` |
| उत्तरकाण्डः | वन्दिकृत-प्रबोधनम् | 7.37.4–9ab | `kanda-7/VandikrtaPrabodhanam.tex` |
| उत्तरकाण्डः | हनूमत्प्रार्थना | 7.40.15–24 | `kanda-7/HanumatPrarthana.tex` |
| उत्तरकाण्डः | श्रीरामायण-फलश्रुतिः | 7.111 | `kanda-7/RamayanaPhalashruti.tex` |
| पारायणघट्टाः | पुत्रीया इष्टिः | 1.15–16 | `parayana/Putrakameshti.tex` |
| पारायणघट्टाः | श्रीरामावतारः | 1.18 | `parayana/Ramavatara.tex` |
| पारायणघट्टाः | गङ्गावतरणप्रारम्भः | 1.34–35 | `parayana/GangavataranaPrarambha.tex` |
| पारायणघट्टाः | विश्वामित्रब्राह्मण्यम् | 1.50–65 | `parayana/VishvamitraBrahmanyam.tex` |
| पारायणघट्टाः | सीताविवाहः | 1.73 | `parayana/SitaVivaha.tex` |
| पारायणघट्टाः | भार्गवजयः | 1.75–76 | `parayana/BhargavaJaya.tex` |
| पारायणघट्टाः | श्रीरामगुणसन्ततिः | 2.1–2 | `parayana/RamaGunaSantati.tex` |
| पारायणघट्टाः | कौसल्यारामसंवादः | 2.21–24 | `parayana/KausalyaRamaSamvada.tex` |
| पारायणघट्टाः | यात्रादानम् | 2.32 | `parayana/YatraDanam.tex` |
| पारायणघट्टाः | जटायुमोक्षदानम् | 3.65–68 | `parayana/JatayuMokshaDanam.tex` |
| पारायणघट्टाः | लङ्काविजयः | 5.3 | `parayana/LankaVijaya.tex` |
| पारायणघट्टाः | जानक्यन्वेषणम् | 5.7–11 | `parayana/JanakiAnveshanam.tex` |
| पारायणघट्टाः | हनूमच्चिन्तनम् | 5.13 | `parayana/HanumacChintanam.tex` |
| पारायणघट्टाः | मैथिलीदर्शनम् | 5.15 | `parayana/MaithiliDarshanam.tex` |
| पारायणघट्टाः | त्रिजटास्वप्नः | 5.27 | `parayana/TrijataSvapna.tex` |
| पारायणघट्टाः | रामाङ्गुलीयकार्पणम् | 5.36 | `parayana/AnguliyakaArpanam.tex` |
| पारायणघट्टाः | काकानुग्रहवृत्तान्तः | 5.38 | `parayana/KakanugrahaVrttanta.tex` |
| पारायणघट्टाः | विभीषणाभयप्रदानम् | 6.17–18 | `parayana/VibhishanaAbhayam.tex` |
| पारायणघट्टाः | रावणमौलिभङ्गः | 6.59 | `parayana/RavanaMauliBhanga.tex` |
| पारायणघट्टाः | सीताञ्जनेयसंवादः | 6.113 | `parayana/SitaAnjaneyaSamvada.tex` |
| पारायणघट्टाः | सीताया रामसन्निधौ नयनम् | 6.114 | `parayana/SitaRamaSannidhi.tex` |
| परिशिष्टम् | कामनावद्भिः पारायणीय-रामायणघट्टप्रदर्शनम् | Umāsaṃhitā | `parishishta/KamanaGhattaPradarshanam.tex` |
