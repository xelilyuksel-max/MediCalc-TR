# MediCalc TR

Türkçe ve İngilizce, çevrimdışı çalışan 13 erişkin hesaplama aracı. `index.html` dosyasını tarayıcıda açın. Dili sağ üstten değiştirin. Sayılarda virgül veya nokta kullanılabilir. Araç değişince girdiler sıfırlanır.

An offline bilingual educational prototype for adults. Open `index.html` locally. No build, analytics, storage or backend. Reference links open external publications. Switching calculators clears inputs.

## Kapsam / Scope

- CKD-EPI 2021, Cockcroft–Gault, FENa, FEUrea
- Corrected calcium, Katz sodium, calculated osmolality, anion gap
- QTc (Bazett and Fridericia), CHA₂DS₂-VASc, HAS-BLED (ESC 2020)
- qSOFA and classic SOFA (Sepsis-3)

Her araçta yöntem ve kaynak bağlantısı bulunur. Klinik doğrulama yapılmadı. Tanı veya tedavi için tek başına kullanmayın. Giriş sınırları teknik kontrollerdir, referans aralıkları değildir. SOFA için 24 saatin en kötü değerlerini kullanın. Bilinmeyen verileri sıfır kabul etmeyin.

No clinical validation. Independently verify results. Input bounds are technical checks, not reference intervals. Do not substitute zeros for unknown measurements. SOFA uses 4 points at bilirubin ≥12 or creatinine ≥5 mg/dL for the respective organ, with the worse renal criterion retained.

## Tests

Run `node test.cjs` with Node 20 or later. Optional browser suite in a Python virtual environment:

    python -m pip install playwright
    python -m playwright install chromium
    python test.py

## Contributions

Use synthetic examples only. Include units, the expected result, a reference and a regression test. Never submit personal data or patient records. Changes need independent clinical review before clinical use.

MIT license.
